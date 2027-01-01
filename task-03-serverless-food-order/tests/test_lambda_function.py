import json
import unittest
from unittest.mock import patch
from src import lambda_function


class TestFoodOrderLambda(unittest.TestCase):

    @patch("src.lambda_function.table")
    def test_create_order_success(self, mock_table):
        """Valid order should return 201 and save to DynamoDB."""
        event = {
            "body": json.dumps({
                "customer_name": "Aarav",
                "items": ["Paneer Pizza", "Coke"],
                "total_amount": 450
            })
        }

        response = lambda_function.lambda_handler(event, None)
        body = json.loads(response["body"])

        self.assertEqual(response["statusCode"], 201)
        self.assertEqual(body["message"], "Order created successfully")
        self.assertEqual(body["order"]["customer_name"], "Aarav")
        self.assertEqual(body["order"]["status"], "CONFIRMED")
        mock_table.put_item.assert_called_once()

    @patch("src.lambda_function.table")
    def test_missing_fields_returns_400(self, mock_table):
        """Missing required fields should return 400 and NOT call DynamoDB."""
        event = {
            "body": json.dumps({
                "customer_name": "Aarav"
                # missing items and total_amount
            })
        }

        response = lambda_function.lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 400)
        mock_table.put_item.assert_not_called()

    def test_invalid_json_returns_400(self):
        """Broken JSON should return 400."""
        event = {"body": "{bad json"}

        response = lambda_function.lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 400)

    @patch("src.lambda_function.table")
    def test_dynamodb_failure_returns_500(self, mock_table):
        """Database error should be caught and return 500."""
        mock_table.put_item.side_effect = Exception("DynamoDB unavailable")
        event = {
            "body": json.dumps({
                "customer_name": "Aarav",
                "items": ["Burger"],
                "total_amount": 199
            })
        }

        response = lambda_function.lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 500)


if __name__ == "__main__":
    unittest.main()

