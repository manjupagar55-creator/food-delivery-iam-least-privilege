 Task 03 – Serverless Application Design

Project
Serverless Food Ordering System

Objective
To build a simple serverless application that receives food orders, processes them using AWS Lambda, and stores order details in Amazon DynamoDB.

AWS Services
- Amazon API Gateway: Receives HTTP requests.
- AWS Lambda: Executes the Python order-processing function.
- Amazon DynamoDB: Stores food order information.

 Application Flow
Customer → API Gateway → AWS Lambda → DynamoDB

 Implementation
The Lambda handler, unit tests, architecture documentation, and configuration details will be added here.

 Testing
Unit tests will verify the Lambda handler's behaviour.

Cold Start and Timeout
The implementation will reuse AWS SDK resources where possible and use an appropriate Lambda timeout.
