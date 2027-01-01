# Multi-Tier Architecture – Food Delivery App (Capstone)

## 1. Architecture Diagram

```text
                        [ Internet ]
                             │
                             ▼
                ┌────────────────────────┐
                │   Internet Gateway     │
                └────────────┬───────────┘
                             │
┌────────────────────────────┼───────────────────────────────────┐
│  VPC (10.0.0.0/16)         │                  [NETWORKING]     │
│                            ▼                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ Public Subnets (AZ-1: 10.0.1.0/24 | AZ-2: 10.0.2.0/24)   │  │
│  │   └── Application Load Balancer (ALB)                    │  │
│  └─────────────────────────┬────────────────────────────────┘  │
│                            │ HTTP (Port 80)                    │
│                            ▼                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ Private App Subnets (10.0.11.0/24 | 10.0.12.0/24)        │  │
│  │   └── EC2 Auto Scaling Group (1–3 instances) [COMPUTE]   │  │
│  │       └── IAM Instance Role (SSM + CW)   [PERMISSIONS]   │  │
│  └─────────────────────────┬────────────────────────────────┘  │
│                            │ PostgreSQL (Port 5432)            │
│                            ▼                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ Private Data Subnets (10.0.21.0/24 | 10.0.22.0/24)       │  │
│  │   └── Amazon RDS PostgreSQL (Multi-AZ)         [DATA]    │  │
│  │       └── 7-Day Automated Backups + Encryption [BACKUP]  │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────┘
                             │
                             ▼
           ┌───────────────────────────────────┐
           │ CloudWatch Alarms & Log Groups    │  [MONITORING]
           └───────────────────────────────────┘
