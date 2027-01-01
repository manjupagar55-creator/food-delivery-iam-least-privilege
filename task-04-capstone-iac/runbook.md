# Operations Runbook – Food Delivery Multi-Tier Stack

## 1. Template Validation & Dry Run (Plan)
Always validate syntax and preview changes before deploying.

### Step A: Validate Template Syntax
    aws cloudformation validate-template \
      --template-body file://infra/template.yaml

Expected result: Returns JSON listing the template parameters (`EnvironmentName`, `DBUsername`, `DBPassword`, `LatestAmiId`) with no syntax errors.

### Step B: Dry Run using a Change Set (Plan)
Creates a deployment plan without modifying live resources:

    aws cloudformation create-change-set \
      --stack-name food-delivery-capstone \
      --change-set-name initial-plan \
      --change-set-type CREATE \
      --template-body file://infra/template.yaml \
      --parameters ParameterKey=DBPassword,ParameterValue=ChangeMe123! \
      --capabilities CAPABILITY_IAM

Inspect the planned resources before executing:

    aws cloudformation describe-change-set \
      --stack-name food-delivery-capstone \
      --change-set-name initial-plan

---

## 2. Deployment
Execute the validated Change Set to provision the environment:

    aws cloudformation execute-change-set \
      --stack-name food-delivery-capstone \
      --change-set-name initial-plan

Wait for completion and retrieve the public ALB URL:

    aws cloudformation describe-stacks \
      --stack-name food-delivery-capstone \
      --query "Stacks[0].Outputs"

---

## 3. Backup & Recovery
- **Automated Backups:** RDS takes daily snapshots during `03:00–04:00 UTC` and retains them for **7 days** (supports Point-in-Time Recovery).
- **Manual Snapshot (Before Major Changes):**

    aws rds create-db-snapshot \
      --db-instance-identifier food-delivery-prod-db \
      --db-snapshot-identifier food-delivery-manual-backup

- **Deletion Safety:** `DeletionPolicy: Snapshot` ensures AWS automatically saves a final database snapshot if the stack is torn down.

---

## 4. Monitoring & Incident Response
- **CloudWatch Alarms:**
  - `HighCPUAlarm`: Triggers if App ASG average CPU exceeds **75%** for 10 minutes — check Auto Scaling activity and scale capacity if needed.
  - `ALB5XXAlarm`: Triggers if ALB returns more than **5** `5XX` errors in 1 minute — check Target Group health checks and `/aws/food-delivery-prod/app` logs in CloudWatch.
- **Secure Access (No SSH):** Connect to private EC2 instances using **AWS Systems Manager Session Manager** instead of opening port 22.

---

## 5. Teardown (Clean Up All Resources)
To avoid ongoing AWS charges, delete the entire stack with one command:

    aws cloudformation delete-stack \
      --stack-name food-delivery-capstone

Verify deletion is complete:

    aws cloudformation wait stack-delete-complete \
      --stack-name food-delivery-capstone

Note: Because `DeletionPolicy: Snapshot` is enabled on RDS, delete the final RDS snapshot manually in the AWS Console if you no longer need it.
