 Architecture Note – Serverless Food Order API

 1. End-to-End Serverless Flow

```text
[ Customer / Mobile App ]
           │
           │  HTTP POST /orders (JSON)
           ▼
[ Amazon API Gateway (HTTP API) ]  <── TRIGGER
           │
           │  Invokes synchronously
           ▼
[ AWS Lambda (Python 3.13) ]       <── FUNCTION
  - Validates JSON & required fields
  - Generates UUID & UTC timestamp
  - Writes item via boto3
           │
           │  PutItem
           ▼
[ Amazon DynamoDB (FoodOrders) ]   <── STORAGE
  - Partition Key: order_id (String)
