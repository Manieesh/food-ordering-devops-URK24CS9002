# FoodExpress — Flask Monolithic Application

**Assignment implementation | Register No: URK24CS9002**

This folder contains the Flask implementation of the Online Food Ordering Application. It is added alongside the existing Node.js monolith, microservices and API Gateway so the original DevOps comparison work remains intact.

## Architecture

A single Flask application handles all eight business modules and uses one shared SQLite database:

1. User management — registration, login, logout and customer profile.
2. Restaurant management — restaurant listing and creation endpoint.
3. Menu management — food item listing and creation endpoint.
4. Shopping cart — add, update quantity and remove items.
5. Order management — checkout and order history.
6. Payment management — simulated payment record; no real money is charged.
7. Order tracking — order status is visible in the customer's order history.
8. Delivery management — delivery record, address and delivery status.

## Requirements

- Python 3.10+
- pip

## Run locally

From the repository root:

```bash
cd flask-monolithic
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows Command Prompt:
.venv\Scripts\activate.bat
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000**. The SQLite database is created automatically at first launch and sample restaurant/menu records are seeded.

## Demo flow

1. Register a customer account.
2. Browse the restaurant menu.
3. Add multiple food items to the cart.
4. Change quantities or remove an item.
5. Place an order and observe the simulated successful payment.
6. Open My Orders to view the order, payment and delivery statuses.

## Useful API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Application and module health |
| POST | `/api/register` | Register customer |
| POST | `/api/login` | Customer login |
| GET | `/api/restaurants` | List restaurants |
| GET | `/api/menu` | List available menu items |
| GET/POST | `/api/cart` | View/add cart items |
| PATCH/DELETE | `/api/cart/<id>` | Update/remove cart item |
| POST | `/api/checkout` | Create order and simulated payment |
| GET | `/api/orders` | Customer order history |
| GET | `/api/deliveries` | Customer delivery details |

## Important notes

- This is an academic local demonstration, not a production payment system.
- Payments are simulated and do not connect to a payment provider.
- The demo secret key must be replaced with an environment variable before deployment.
- The order-status update endpoint is intended for demonstration/admin testing and should be protected by an admin role in a production system.
