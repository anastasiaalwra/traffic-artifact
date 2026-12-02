#!/usr/bin/env bash
# Launch one capture instance that runs src/aws/run_capture.sh from user data,
# uploads to S3 and terminates itself. Run from AWS CloudShell (us-east-1).
#
# usage: bash src/aws/launch.sh <run-name> <instance-type> <bucket> [git-ref] [passes] [per-pass]
#   smoke: bash src/aws/launch.sh c7g_smoke c7g.2xlarge <bucket> 46ad164 1 2
#   full:  bash src/aws/launch.sh c7i_r1    c7i.2xlarge <bucket> 46ad164
#
# Code: the GitHub repo is private, so the instance cannot clone it. It gets the code from a
# git bundle in the bucket instead (any bundle whose history contains <git-ref>):
#   git bundle create repo.bundle <branch>  &&  aws s3 cp repo.bundle s3://<bucket>/code/repo.bundle
# A git "insteadOf" rule points run_capture.sh's own clone of the GitHub URL at that copy, so the
# pre-registered run_capture.sh runs unchanged and still checks out and records <git-ref>.
set -euo pipefail

RUN="${1:?run name}"; TYPE="${2:?instance type}"; BUCKET="${3:?bucket}"
REF="${4:-46ad164}"; PASSES="${5:-5}"; PER_PASS="${6:-20}"
BUCKET="${BUCKET#s3://}"
export AWS_DEFAULT_REGION="${AWS_DEFAULT_REGION:-us-east-1}"

ARCH=$(aws ec2 describe-instance-types --instance-types "$TYPE" \
        --query 'InstanceTypes[0].ProcessorInfo.SupportedArchitectures[0]' --output text)
case "$TYPE" in
  g*|p*) PARAM=/aws/service/deeplearning/ami/x86_64/base-oss-nvidia-driver-gpu-ubuntu-24.04/latest/ami-id ;;
  *)     [ "$ARCH" = "arm64" ] && A=arm64 || A=amd64
         PARAM=/aws/service/canonical/ubuntu/server/24.04/stable/current/$A/hvm/ebs-gp3/ami-id ;;
esac
AMI=$(aws ssm get-parameter --name "$PARAM" --query Parameter.Value --output text)
read -r ROOTDEV SNAPGB < <(aws ec2 describe-images --image-ids "$AMI" \
        --query 'Images[0].[RootDeviceName,BlockDeviceMappings[0].Ebs.VolumeSize]' --output text)
DISK=$(( SNAPGB > 30 ? SNAPGB : 30 ))
echo "run=$RUN type=$TYPE arch=$ARCH ami=$AMI disk=${DISK}GB ref=$REF passes=$PASSES per_pass=$PER_PASS"

REPO_URL=https://github.com/<org>/<repo>.git
CODE_KEY=code/repo.bundle
CODE_BYTES=$(aws s3api head-object --bucket "$BUCKET" --key "$CODE_KEY" --query ContentLength --output text) \
  || { echo "missing s3://$BUCKET/$CODE_KEY (see the Code note at the top)"; exit 1; }
CODE_URL=$(aws s3 presign "s3://$BUCKET/$CODE_KEY" --expires-in 3600)   # fetched within minutes of boot
echo "code: s3://$BUCKET/$CODE_KEY (${CODE_BYTES} bytes)"

# Boot wrapper (user data).
# - cloud-init runs user data while systemd is still booting, and Ollama's installer only enables
#   and starts its service when "systemctl is-system-running" says running or degraded, so from
#   user data the API never came up (smoke run 2, 2026-11-29: curl rc=7). The script therefore
#   re-runs itself as a transient systemd unit that first waits for boot to finish.
# - run_capture.sh uploads its own log only once its venv (and so the aws CLI) exists, so earlier
#   failures left no trace (smoke run 1). The wrapper logs everything to /var/log/slm_boot.log and
#   uploads it to s3://<bucket>/<run>/boot.log with the instance role (curl SigV4, no aws CLI).
# - Before run_capture.sh it installs tshark and runs two throwaway captures, so the run's first
#   real capture does not start cold (smoke run 3 lost its first sample that way).
# - run_capture.sh runs with its NO_SHUTDOWN=1 switch so the wrapper powers off: at once on success,
#   after GRACE minutes on failure (time to look in over SSM), terminating the instance either way.
GRACE=20
S3_HOST="$BUCKET.s3.$AWS_DEFAULT_REGION.amazonaws.com"
USERDATA=$(cat <<EOF
#!/bin/bash
if [ -z "\${SLM_UNIT:-}" ]; then
  cp "\$0" /opt/slm_boot.sh && systemd-run --unit=slm-capture --setenv=SLM_UNIT=1 /bin/bash /opt/slm_boot.sh && exit 0
  echo "slm: could not start the slm-capture unit"; shutdown -h now; exit 1
fi
systemctl is-system-running --wait >/dev/null 2>&1 || true
exec > >(tee -a /var/log/slm_boot.log) 2>&1
echo "=== boot finished: systemd \$(systemctl is-system-running) \$(date -Iseconds)"
export HOME=/root
put() {  # put <file> <s3-key>, signed with the instance role's credentials
  local tok AK SK ST
  tok=\$(curl -sf -X PUT http://169.254.169.254/latest/api/token -H 'X-aws-ec2-metadata-token-ttl-seconds: 300')
  read -r AK SK ST < <(curl -sf -H "X-aws-ec2-metadata-token: \$tok" \\
      http://169.254.169.254/latest/meta-data/iam/security-credentials/slm-capture-ec2 |
    python3 -c 'import json,sys; c=json.load(sys.stdin); print(c["AccessKeyId"], c["SecretAccessKey"], c["Token"])')
  curl -fsS --retry 3 --aws-sigv4 'aws:amz:$AWS_DEFAULT_REGION:s3' --user "\$AK:\$SK" \\
    -H "x-amz-security-token: \$ST" -T "\$1" "https://$S3_HOST/\$2" >/dev/null
}
finish() {  # finish <rc> <step>
  echo "=== boot wrapper: rc=\$1 step=\$2 \$(date -Iseconds)"
  if [ "\$1" -ne 0 ]; then
    echo "--- apt/dpkg processes:"; ps -eo pid,etime,cmd | grep -E '[a]pt|[d]pkg|[u]nattended' || echo none
    echo "--- disk:"; df -h / | tail -1
  fi
  sleep 2; cp /var/log/slm_boot.log /run/slm_boot.log
  put /run/slm_boot.log $RUN/boot.log && echo "boot.log uploaded" || echo "boot.log upload FAILED"
  if [ "\$1" -eq 0 ]; then shutdown -h now; else
    echo "FAILED at \$2 (rc=\$1), see boot.log" > /run/slm_failed; put /run/slm_failed $RUN/FAILED
    shutdown -h +$GRACE "slm: failed at \$2"
  fi
  exit "\$1"
}
echo "=== boot wrapper $RUN ref=$REF \$(date -Iseconds)"
mkdir -p /opt/code && cd /opt/code || finish 1 mkdir
curl -fsS --retry 5 -o repo.bundle '$CODE_URL' || finish 1 "code bundle download"
git init -q --bare repo.git || finish 1 "git init"
git -C repo.git fetch -q /opt/code/repo.bundle '+refs/heads/*:refs/heads/*' || finish 1 "bundle fetch"
rm -f repo.bundle
git -C repo.git symbolic-ref HEAD "\$(git -C repo.git for-each-ref --format='%(refname)' refs/heads | head -1)"
git config --system url./opt/code/repo.git.insteadOf $REPO_URL || finish 1 "git config"
git -C repo.git show $REF:src/aws/run_capture.sh > run_capture.sh || finish 1 "ref $REF not in the bundle"
echo "code bundle imported: $REF = \$(git -C repo.git rev-parse $REF)"
for _ in \$(seq 1 60); do   # a timer-started apt run right after boot would hold the dpkg lock
  fuser /var/lib/dpkg/lock-frontend /var/lib/apt/lists/lock >/dev/null 2>&1 || break
  echo "waiting for the apt/dpkg lock"; sleep 5
done
# Warm up the capture tool. capture_interleaved.py sends each prompt a fixed 1.0 s after starting
# tshark, and on a fresh instance the run's first capture missed the start of its response
# (smoke run 3: falcon3_1b_single_1.pcap began mid-stream, so its CSV came out empty). Two
# throwaway 2 s captures log how long tshark takes to start, cold and then warm. run_capture.sh
# installs the same package again, which is then a no-op.
export DEBIAN_FRONTEND=noninteractive
apt-get update -q >/dev/null && apt-get install -y -q tshark >/dev/null || finish 1 "tshark install (warm-up)"
for n in cold warm; do
  t0=\$(date +%s.%N)
  timeout 20 tshark -i lo -a duration:2 -w /run/slm_warmup.pcap 2>&1 | while read -r l; do
    [ "\${l#Capturing}" != "\$l" ] && echo "tshark warm-up (\$n): capturing after \$(awk -v a=\$t0 -v b=\$(date +%s.%N) 'BEGIN{printf "%.2f", b-a}') s"
  done
done
rm -f /run/slm_warmup.pcap
NO_SHUTDOWN=1 bash /opt/code/run_capture.sh $RUN s3://$BUCKET $REF $PASSES $PER_PASS
finish \$? run_capture.sh
EOF
)

ID=$(aws ec2 run-instances --instance-type "$TYPE" --image-id "$AMI" --count 1 \
  --iam-instance-profile Name=slm-capture-ec2 \
  --instance-initiated-shutdown-behavior terminate \
  --metadata-options HttpTokens=required \
  --block-device-mappings "[{\"DeviceName\":\"$ROOTDEV\",\"Ebs\":{\"VolumeSize\":$DISK,\"VolumeType\":\"gp3\",\"DeleteOnTermination\":true}}]" \
  --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=slm-$RUN},{Key=Project,Value=slm-fingerprint}]" \
  --user-data "$USERDATA" --query 'Instances[0].InstanceId' --output text)

echo "launched $ID"
echo "progress: aws ssm start-session --target $ID   then: sudo tail -f /var/log/run_capture_$RUN.log"
echo "results:  aws s3 ls s3://$BUCKET/$RUN/ --recursive | tail"
echo "running:  aws ec2 describe-instances --filters Name=tag:Project,Values=slm-fingerprint Name=instance-state-name,Values=pending,running --query 'Reservations[].Instances[].[InstanceId,InstanceType,Tags[?Key==\`Name\`]|[0].Value]' --output table"
