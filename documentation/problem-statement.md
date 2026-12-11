# Problem Statement — Food Ordering Application

Design and implement a food-ordering system that lets a customer browse restaurants and menus, maintain a cart, place an order, simulate payment and view delivery progress. Implement the same business domain using monolithic and microservices styles, then introduce an API Gateway as the single client entry point.

## Actors
- Customer: browses menu and places orders.
- Restaurant: provides menu items and prepares orders (represented in the demo data).
- Delivery partner: receives an assignment and updates delivery status (represented by the delivery service).
- Platform: coordinates order, payment and tracking information.

## Functional scope
1. List restaurants and menu items.
2. Add items to a customer cart.
3. Create an order and calculate its total.
4. Simulate payment without processing real transactions.
5. Create delivery and tracking records.
6. Expose health endpoints for operational visibility.

## Non-functional learning goals
Compare coupling, deployment units, scalability boundaries, fault isolation, data ownership and operational complexity. The sample intentionally uses in-memory data and demo identity; it is not a production commerce platform.
