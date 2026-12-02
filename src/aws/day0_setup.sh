#!/usr/bin/env bash
# Day-0 AWS setup for plans/ (README.md "Do first"). Safe to re-run: every step
# checks what already exists. Costs nothing by itself.
#
# Easiest place to run it: AWS CloudShell (console, top bar ">_" icon, region us-east-1):
#   git clone https://github.com/<org>/<repo>.git
#   cd AI_traffic_classification && git checkout <branch-with-this-file>
#   bash src/aws/day0_setup.sh <bucket-name> <alert-email> [path/to/kaggle/prompts.jsonl]
#
# What it does (us-east-1):
#   1. requests EC2 quota increases: G/VT on-demand -> 8 vCPU, Standard on-demand -> 128 vCPU
#   2. creates a cost budget ($120) with e-mail alerts at $60 / $100 / $115 of GROSS usage
#      (credits excluded, otherwise the credits hide the spend and no alert ever fires)
#   3. creates a private S3 bucket for the runs
#   4. creates the IAM role + instance profile "slm-capture-ec2" (S3 access to that bucket
#      only, plus SSM Session Manager so no SSH port needs to be opened)
#   5. uploads prompts.jsonl (the original Kaggle file if given, else rebuilt from the
#      frozen 100 prompts with src/aws/make_prompts.py)
set -euo pipefail

BUCKET="${1:?bucket name, e.g. slm-fingerprint-runs-<something-unique>}"
EMAIL="${2:?e-mail address for budget alerts}"
PROMPTS="${3:-}"
REGION=us-east-1
ROLE=slm-capture-ec2
BUDGET=slm-fingerprint-aws
export AWS_DEFAULT_REGION=$REGION

ACCT=$(aws sts get-caller-identity --query Account --output text)
echo "account $ACCT, region $REGION"

# --- 1. quotas ----------------------------------------------------------------
request_quota() {   # code, expected-name-substring, wanted vCPUs
    local code=$1 name=$2 want=$3 cur qname
    qname=$(aws service-quotas get-service-quota --service-code ec2 --quota-code "$code" --query Quota.QuotaName --output text)
    cur=$(aws service-quotas get-service-quota --service-code ec2 --quota-code "$code" --query Quota.Value --output text)
    case "$qname" in *"$name"*) ;; *) echo "!! quota $code is '$qname', expected '$name'; skipping"; return;; esac
    if [ "${cur%.*}" -ge "$want" ]; then
        echo "quota ok: $qname = $cur"
    elif aws service-quotas list-requested-service-quota-change-history-by-quota --service-code ec2 --quota-code "$code" \
            --query "RequestedQuotas[?Status=='PENDING' || Status=='CASE_OPENED'].Id" --output text | grep -q .; then
        echo "quota request already pending: $qname (current $cur)"
    else
        aws service-quotas request-service-quota-increase --service-code ec2 --quota-code "$code" --desired-value "$want" \
            --query "RequestedQuota.[QuotaName,DesiredValue,Status]" --output text
    fi
}
request_quota L-DB2E81BA "G and VT" 8
request_quota L-1216C47A "Standard" 128

# --- 2. budget ----------------------------------------------------------------
if aws budgets describe-budget --account-id "$ACCT" --budget-name "$BUDGET" >/dev/null 2>&1; then
    echo "budget exists: $BUDGET"
else
    notif() { printf '{"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":%s,"ThresholdType":"ABSOLUTE_VALUE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"%s"}]}' "$1" "$EMAIL"; }
    aws budgets create-budget --account-id "$ACCT" \
        --budget "{\"BudgetName\":\"$BUDGET\",\"BudgetLimit\":{\"Amount\":\"120\",\"Unit\":\"USD\"},\"TimeUnit\":\"ANNUALLY\",\"BudgetType\":\"COST\",\"CostTypes\":{\"IncludeCredit\":false,\"IncludeRefund\":false}}" \
        --notifications-with-subscribers "[$(notif 60),$(notif 100),$(notif 115)]"
    echo "budget created: $BUDGET (alerts at \$60/\$100/\$115 gross; AWS updates spend data a few times a day, so alerts lag)"
fi

# --- 3. S3 bucket ---------------------------------------------------------------
if aws s3api head-bucket --bucket "$BUCKET" 2>/dev/null; then
    echo "bucket exists: s3://$BUCKET"
else
    aws s3api create-bucket --bucket "$BUCKET" >/dev/null
    aws s3api put-public-access-block --bucket "$BUCKET" --public-access-block-configuration \
        BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
    echo "bucket created: s3://$BUCKET (private)"
fi

# --- 4. IAM role + instance profile ---------------------------------------------
if aws iam get-role --role-name "$ROLE" >/dev/null 2>&1; then
    echo "role exists: $ROLE"
else
    aws iam create-role --role-name "$ROLE" --description "SLM fingerprinting capture instances" \
        --assume-role-policy-document '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},"Action":"sts:AssumeRole"}]}' >/dev/null
    echo "role created: $ROLE"
fi
aws iam put-role-policy --role-name "$ROLE" --policy-name s3-runs-bucket --policy-document "{
  \"Version\":\"2012-10-17\",
  \"Statement\":[
    {\"Effect\":\"Allow\",\"Action\":[\"s3:ListBucket\"],\"Resource\":\"arn:aws:s3:::$BUCKET\"},
    {\"Effect\":\"Allow\",\"Action\":[\"s3:GetObject\",\"s3:PutObject\"],\"Resource\":\"arn:aws:s3:::$BUCKET/*\"}
  ]}"
aws iam attach-role-policy --role-name "$ROLE" --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore
if ! aws iam get-instance-profile --instance-profile-name "$ROLE" >/dev/null 2>&1; then
    aws iam create-instance-profile --instance-profile-name "$ROLE" >/dev/null
    aws iam add-role-to-instance-profile --instance-profile-name "$ROLE" --role-name "$ROLE"
    echo "instance profile created: $ROLE"
else
    echo "instance profile exists: $ROLE"
fi

# --- 5. prompts -------------------------------------------------------------------
HERE=$(cd "$(dirname "$0")/../.." && pwd)
TMP=$(mktemp -d)
if [ -n "$PROMPTS" ]; then
    cp "$PROMPTS" "$TMP/prompts.jsonl"
    want=02d0d87e42021599d84b616ad77731e4c8226bcb6833c4b5cfd1b1b004e2c45e
    got=$(sha256sum "$TMP/prompts.jsonl" | awk '{print $1}')
    [ "$got" = "$want" ] || { echo "!! $PROMPTS sha256 $got != Kaggle file $want"; exit 1; }
    echo "prompts: original Kaggle file (sha256 ok)"
else
    python3 "$HERE/src/aws/make_prompts.py" \
        "$HERE/datasets/dataset3_interleaved/provenance_interleaved/prompts_used.jsonl" "$TMP/prompts.jsonl"
    echo "prompts: rebuilt from the frozen 100 prompts"
fi
aws s3 cp --only-show-errors "$TMP/prompts.jsonl" "s3://$BUCKET/prompts.jsonl"
echo "uploaded s3://$BUCKET/prompts.jsonl"

echo
echo "Done. Check: Service Quotas > Quota request history (G/VT approval can take 1-3 days),"
echo "and confirm the AWS Budgets subscription e-mail if one arrives."
