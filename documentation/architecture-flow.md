# FoodExpress Architecture Flow

## 1. Monolithic request flow

```text
Customer / Browser
       |
       v
Frontend (HTML, CSS, JavaScript)
       |
       v
Single Node.js + Express Application
       |
       +--> User module
       +--> Restaurant module
       +--> Menu module
       +--> Cart module
       +--> Order module
       +--> Payment module (simulated)
       +--> Delivery module
       |
       v
Shared in-memory data store
```

Every module belongs to the same application and runs in one Node.js process.

## 2. Microservices request flow

```text
Customer / Browser
       |
       v
Frontend (port 5173)
       |
       v
API Gateway (port 5000)
       |
       +--> User Service        : 5001
       +--> Restaurant Service  : 5002
       +--> Menu Service        : 5003
       +--> Cart Service        : 5004
       +--> Order Service       : 5005
       +--> Payment Service     : 5006
       +--> Tracking Service    : 5007
       +--> Delivery Service    : 5008
```

Each service is an independent Node.js process with its own in-memory state in this educational implementation.

## 3. Order lifecycle

```text
Customer
   |
   v
Browse restaurant and menu
   |
   v
Add menu item to cart
   |
   v
Submit order
   |
   v
Order Service creates order
   |
   v
Payment Service records simulated payment
   |
   v
Delivery Service records delivery
   |
   v
Tracking Service records status updates
   |
   v
Customer views order status
```

The current browser UI demonstrates menu browsing and order creation. Payment, tracking and delivery services have their own REST endpoints, but are not yet wired into a single end-to-end checkout workflow. The diagrams represent the intended logical architecture, not a claim that every cross-service interaction is implemented.
