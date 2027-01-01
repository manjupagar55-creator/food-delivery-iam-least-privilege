import json
import os
import uuid
from datetime import datetime, timezone
import boto3

# COLD START OPTIMIZATION:
# Initialize the DynamoDB client OUTSIDE the handler.
# AWS Lambda reuses this connection across warm invocations instead of reconnecting every time.
TABLE_NAME = os.environ.get("ORDERS_TABLE", "FoodOrders")
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    """
    Triggered by API Gateway (HTTP POST /orders).
    Validates a food order and saves it to DynamoDB.
    """
    try:
        # 1. Parse the incoming request body from API Gateway
        body = event.get("body", "{}")
        if isinstance(body, str):
            data = json.loads(body)
        else:
            data = body

        # 2. Validate required fields
        customer_name = data.get("customer_name")
        items = data.get("items")
        total_amount = data.get("total_amount")

        if not customer_name or not items or total_amount is None:
            return {
                "statusCode": 400,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({
                    "error": "Missing required fields: customer_name, items, and total_amount are required."
                }),
            }

        # 3. Build the order record
        order = {
            "order_id": str(uuid.uuid4()),
            "customer_name": customer_name,
            "items": items,
            "total_amount": str(total_amount),  # Stored as string to avoid DynamoDB float issues
            "status": "CONFIRMED",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        # 4. Save the order to DynamoDB
        table.put_item(Item=order)

        # 5. Return success response to API Gateway
        return {
            "statusCode": 201,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "message": "Order created successfully",
                "order": order,
            }),
        }

    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Invalid JSON in request body."}),
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": f"Internal server error: {str(e)}"}),
        }
