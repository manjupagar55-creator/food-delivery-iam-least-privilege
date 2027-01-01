# Task 04 – Capstone: Multi-Tier App as Code (IaC)

## Overview
A complete, production-style **multi-tier AWS environment** for the **Food Delivery App**, defined entirely as **AWS CloudFormation Infrastructure as Code (IaC)**.

## What Is Included
- **Networking:** VPC (`10.0.0.0/16`), 2 Public Subnets, 2 Private App Subnets, 2 Private Data Subnets, Internet Gateway, Route Tables, and chained Security Groups.
- **Compute:** Internet-facing Application Load Balancer (ALB) + EC2 Auto Scaling Group in private subnets.
- **Data:** Multi-AZ, encrypted Amazon RDS PostgreSQL instance in private data subnets.
- **Permissions:** Least-privilege IAM Role & Instance Profile (SSM + CloudWatch only).
- **Backup & Monitoring:** 7-day RDS automated backups, `DeletionPolicy: Snapshot`, CloudWatch Log Group, and CPU/5XX alarms.

## Repository Structure
- `infra/template.yaml` – Complete AWS CloudFormation template.
- `architecture.md` – Visual multi-tier architecture diagram and design decisions.
- `runbook.md` – Step-by-step instructions for template validation, dry-run change sets, deployment, backup, monitoring, and teardown.

## Quick Start (Validate & Dry Run)
1. Validate CloudFormation syntax:

    aws cloudformation validate-template --template-body file://infra/template.yaml

2. Create a dry-run deployment plan (Change Set):

    aws cloudformation create-change-set \
      --stack-name food-delivery-capstone \
      --change-set-name initial-plan \
      --change-set-type CREATE \
      --template-body file://infra/template.yaml \
      --parameters ParameterKey=DBPassword,ParameterValue=ChangeMe123! \
      --capabilities CAPABILITY_IAM

See [runbook.md](./runbook.md) for full deployment, monitoring, and teardown commands.
