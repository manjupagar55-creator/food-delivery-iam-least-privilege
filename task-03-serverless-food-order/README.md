# Task 03 – Serverless Application Design

## Project
Serverless Food Ordering System (`POST /orders`)

## End-to-End Flow
`Customer → Amazon API Gateway (HTTP API) → AWS Lambda (Python 3.13) → Amazon DynamoDB`

- **Trigger:** Amazon API Gateway (`POST /orders`)
- **Function:** AWS Lambda (`src/lambda_function.py`)
- **Storage:** Amazon DynamoDB (`FoodOrders` table)

## Repository Structure
- `src/lambda_function.py` – Lambda handler with input validation and cold-start optimization.
- `tests/test_lambda_function.py` – Unit tests using `unittest` and `unittest.mock` (no AWS account required).
- `architecture.md` – Detailed architecture, cold-start, and timeout decisions.
- `requirements.txt` – Python dependencies (`boto3`).

## How to Run Unit Tests Locally
1. Clone the repository and navigate to this folder:
   git clone https://github.com/manjupagar55-creator/food-delivery-iam-least-privilege.git
   cd food-delivery-iam-least-privilege/task-03-serverless-food-order

2. Install dependencies:
   pip install -r requirements.txt

3. Run the unit tests:
   python -m unittest discover -s tests -v
