# AWS IAM & Least Privilege - Food Delivery App (Task 02)

Aligned with the Task 01 AWS Pricing Calculator estimate in `ap-south-1` (Mumbai) totaling $1.32/month ($15.84/year) across S3, CloudFront, Cognito, API Gateway, Lambda, DynamoDB, and CloudWatch. `111122223333` is a placeholder account ID.

## Repository Structure

- [README.md](./README.md)
- [policies/](./policies)
  - [lambda-order-api-role.json](./policies/lambda-order-api-role.json)
  - [support-auditor-role.json](./policies/support-auditor-role.json)
  - [cicd-deploy-role.json](./policies/cicd-deploy-role.json)

## Deliberate Denials

- **Lambda Order API Role:** Cannot create users, attach IAM policies, delete the S3 bucket, or delete the `foodapp-orders` table.
- **Support Auditor Role:** Cannot write/delete DynamoDB records, invoke Lambda, or modify Cognito users.
- **CI/CD Deploy Role:** Cannot read/modify `foodapp-orders`, read CloudWatch log events, or manage IAM roles.

- **CI/CD Deploy Role:** Cannot read/modify `foodapp-orders`, read CloudWatch log events, or manage IAM roles.
