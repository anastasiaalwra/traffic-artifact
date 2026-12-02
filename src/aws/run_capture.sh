#!/usr/bin/env bash
# One hardware run of plans/aws_hardware_transfer.md (section 5), on a fresh instance.
# Runs the dataset3 interleaved pipeline unchanged, uploads everything to S3, then
# shuts the instance down (launch it with "instance-initiated shutdown = terminate").
#
# usage (as root, e.g. from EC2 user data or an SSM session):
#   bash run_capture.sh <run-name> <s3://bucket> [git-ref] [passes] [per-pass]
#   e.g. bash run_capture.sh c7i_r1 s3://my-bucket <prereg-commit>
#        bash run_capture.sh c7g_smoke s3://my-bucket <prereg-commit> 1 2     # smoke test
#
# Set NO_SHUTDOWN=1 to keep the instance running at the end (debugging only).
set -euo pipefail

RUN="${1:?run name, e.g. c7i_r1}"
BUCKET="${2:?s3://bucket}"
REF="${3:-main}"
PASSES="${4:-5}"
PER_PASS="${5:-20}"
N=$((PASSES * PER_PASS))

OLLAMA_VERSION_PIN="0.32.5"
REPO_URL="https://github.com/<org>/<repo>.git"
WORK=/opt/slm
LOG=/var/log/run_capture_${RUN}.log
DEST="${BUCKET%/}/${RUN}"

exec > >(tee -a "$LOG") 2>&1
echo "=== run_capture $RUN  ref=$REF  passes=$PASSES per_pass=$PER_PASS  $(date -Iseconds)"

finish() {
    local rc=$?
    echo "=== finished rc=$rc $(date -Iseconds)"
    # Upload whatever exists (also on failure), so nothing is lost and nothing idles.
    if [ -d "$WORK/repo/datasets/dataset3_interleaved" ]; then
        cd "$WORK/repo/datasets/dataset3_interleaved"
        for d in pcaps_interleaved csvs_interleaved "provenance_${RUN}"; do
            [ -d "$d" ] && "$WORK/venv/bin/aws" s3 sync --only-show-errors "$d" "$DEST/$d" || true
        done
    fi
    [ -x "$WORK/venv/bin/aws" ] && "$WORK/venv/bin/aws" s3 cp --only-show-errors "$LOG" "$DEST/run_capture.log" || true
    [ "$rc" -ne 0 ] && echo "FAILED" | "$WORK/venv/bin/aws" s3 cp - "$DEST/FAILED" 2>/dev/null || true
    [ "${NO_SHUTDOWN:-0}" = "1" ] || shutdown -h now
}
trap finish EXIT

# --- 1. quiet the machine (no background upgrades during the capture) -------
systemctl disable --now unattended-upgrades apt-daily.timer apt-daily-upgrade.timer 2>/dev/null || true
snap refresh --hold=forever 2>/dev/null || true     # keep snapd (the SSM agent is a snap), stop auto-refresh

# --- 2. system packages, pinned Ollama ---------------------------------------
export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -y -q tshark python3-venv git curl
curl -fsSL https://ollama.com/install.sh | OLLAMA_VERSION="$OLLAMA_VERSION_PIN" sh
for _ in $(seq 1 30); do curl -sf http://localhost:11434/api/version >/dev/null && break; sleep 2; done
curl -sf http://localhost:11434/api/version

# --- 3. code + python deps ---------------------------------------------------
mkdir -p "$WORK"
git clone -q "$REPO_URL" "$WORK/repo"
cd "$WORK/repo"
git checkout -q "$REF"
echo "code: $(git rev-parse HEAD)"
python3 -m venv "$WORK/venv"
# shellcheck disable=SC1091
. "$WORK/venv/bin/activate"
pip install -q -r src/setup/requirements.txt awscli "httpx[http2]"

# --- 4. models + digest check ------------------------------------------------
bash src/setup/pull_models.sh
REF_LIST=datasets/dataset3_interleaved/provenance_interleaved/ollama_list.txt
DIGEST_NOTE="all 6 model IDs match laptop A (provenance_interleaved/ollama_list.txt)"
while read -r name id _; do
    [ "$name" = "NAME" ] && continue
    got=$(ollama list | awk -v n="$name" '$1==n {print $2}')
    if [ "$got" != "$id" ]; then
        echo "!! digest mismatch: $name laptopA=$id here=${got:-missing}"
        DIGEST_NOTE="MISMATCH vs laptop A (see run log); AWS runs remain comparable with each other"
    fi
done < "$REF_LIST"
echo "digests: $DIGEST_NOTE"

# --- 5. GPU sanity check (fail fast instead of silently running on CPU) ------
if command -v nvidia-smi >/dev/null 2>&1 && nvidia-smi -L >/dev/null 2>&1; then
    curl -s http://localhost:11434/api/generate -d '{"model":"tinyllama","prompt":"hi","stream":false}' >/dev/null
    ollama ps | tee /tmp/ollama_ps.txt
    grep -q "100% GPU" /tmp/ollama_ps.txt || { echo "!! GPU present but Ollama is not at 100% GPU"; exit 1; }
fi

# --- 6. capture (unchanged dataset3 pipeline) --------------------------------
cd datasets/dataset3_interleaved
rm -rf csvs_interleaved pcaps_interleaved        # never mix with laptop A's committed CSVs
"$WORK/venv/bin/aws" s3 cp --only-show-errors "${BUCKET%/}/prompts.jsonl" prompts.jsonl
sha256sum prompts.jsonl

# Instance facts for the provenance report (IMDSv2).
TOK=$(curl -s -X PUT http://169.254.169.254/latest/api/token -H "X-aws-ec2-metadata-token-ttl-seconds: 600" || true)
md() { curl -s -H "X-aws-ec2-metadata-token: $TOK" "http://169.254.169.254/latest/meta-data/$1" || echo N/A; }
cat > experiment_params.md <<EOF
- Run: ${RUN}
- Capture: capture_interleaved.py --passes ${PASSES} --per-pass ${PER_PASS} - 1 prompt = 1 pcap = 1 sample, interface \`lo\`, N=${N}/model.
- Ollama API: /api/generate, stream=true. temperature/num_predict NOT set -> Ollama DEFAULTS.
- Capture timings: start_settle=1.0s, close_settle=2.0s, kill_wait=2.0s.
- EC2 instance type: $(md instance-type)
- EC2 AMI: $(md ami-id)
- EC2 availability zone: $(md placement/availability-zone)
- Ollama version pin: ${OLLAMA_VERSION_PIN}
- Model digests: ${DIGEST_NOTE}
- Plan: plans/aws_hardware_transfer.md
EOF

python3 capture_interleaved.py --passes "$PASSES" --per-pass "$PER_PASS"
python3 pcaps_to_csv_interleaved.py
bash ../../src/provenance/collect_provenance.sh "$N" "provenance_${RUN}" csvs_interleaved/models pcaps_interleaved/slms experiment_params.md
cp experiment_params.md pcaps_interleaved/capture_config.json "provenance_${RUN}/"
lscpu > "provenance_${RUN}/lscpu.txt"
ollama ps > "provenance_${RUN}/ollama_ps.txt" 2>&1 || true
command -v nvidia-smi >/dev/null 2>&1 && nvidia-smi -q > "provenance_${RUN}/gpu.txt" 2>&1 || true

echo "=== capture done: $(find csvs_interleaved/models -name '*.csv' | wc -l) CSVs"
# finish() uploads to $DEST and shuts down.
