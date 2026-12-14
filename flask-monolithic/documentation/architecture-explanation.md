# FoodExpress — Monolithic Architecture Explanation

## 1. Overview

FoodExpress is implemented as one Python Flask application. The browser sends HTTP requests to the Flask server. The same application contains the routes and business logic for all eight required modules. The modules use one shared SQLite database through Flask-SQLAlchemy.

## 2. Architecture components

- **Customer / Browser:** Displays the user interface and sends requests using JavaScript Fetch.
- **Frontend:** HTML, CSS and JavaScript served by Flask from the templates and static folders.
- **Single Flask application:** One process hosts user, restaurant, menu, cart, order, payment, tracking and delivery functionality.
- **Shared database:** SQLite stores customers, restaurants, menu items, cart items, orders, order items, payments and delivery records.

## 3. Eight application modules

| Module | Responsibility | Main data |
|---|---|---|
| User Management | Registration, login and profile | User |
| Restaurant Management | Restaurant details | Restaurant |
| Menu Management | Food item details and prices | MenuItem |
| Shopping Cart | Customer cart and quantities | CartItem |
| Order Management | Checkout and order history | Order, OrderItem |
| Payment Management | Simulated payment status | Payment |
| Order Tracking | Order progress | Order.status |
| Delivery Management | Delivery assignment and status | Delivery |

## 4. Request flow

1. A customer opens the website in a browser.
2. Flask serves the HTML, CSS and JavaScript frontend.
3. JavaScript calls Flask API routes over HTTP.
4. The relevant route validates the request and executes the module's business logic.
5. Flask-SQLAlchemy reads or writes records in the shared SQLite database.
6. Flask returns JSON and the frontend updates the page.

## 5. Order workflow

Customer login → Browse restaurants/menu → Add items to cart → Update cart → Checkout → Create order and order items → Create simulated payment record → Create delivery record → Display order and delivery status.

## 6. Why this is monolithic

All business modules are part of one deployable Flask application. They run in one application process and share one database. The modules are logically separated by routes and data models, but they are not independently deployed services. Internal module interaction occurs through Python functions, shared models and the common database.

## 7. Advantages and limitations

**Advantages:** Simple deployment, centralized codebase, direct internal calls, straightforward local testing and a shared transaction boundary.

**Limitations:** The application is deployed as one unit; scaling individual modules independently is not possible; a failure in the application process can affect all modules.

## 8. Demonstration checklist

- Register and log in.
- Display restaurant and menu information.
- Add, update and remove cart items.
- Place an order.
- Show simulated payment status.
- Show order tracking status.
- Show delivery details.
