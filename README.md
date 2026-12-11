# FoodExpress — Monolithic, Microservices & API Gateway

**Academic learning project | URK24CS9002**

This repository compares three ways to build the same food-ordering domain:

1. `monolithic/` — one Express application and one in-memory data store.
2. `microservices/` — eight independently runnable service processes plus a browser UI.
3. `api-gateway/` — a gateway that exposes one client-facing API and routes requests to the services.

> Learning/demo scope: data is stored in memory, so it resets when a process restarts. Payment is simulated; no real money is charged. Add a persistent database, authentication, validation, rate limiting and production secrets before deployment.

## Requirements
- Node.js 18+ and npm
- A modern browser

## 1. Run the monolith
```bash
cd monolithic
npm install
npm start
```
Open http://localhost:3000.

## 2. Run microservices
```bash
cd microservices
npm install
npm run start:all
```
Open http://localhost:5173. The eight services use ports 5001–5008: users, restaurants, menu, cart, orders, payments, tracking, deliveries.

## 3. Run the API gateway
Start the microservices first, then in another terminal:
```bash
cd api-gateway
npm install
npm start
```
Gateway: http://localhost:5000. Health: `GET /health`. It proxies `/api/users`, `/api/restaurants`, `/api/menu`, `/api/cart`, `/api/orders`, `/api/payments`, `/api/tracking`, and `/api/deliveries`.

## Diagrams
Open `.drawio` sources in https://app.diagrams.net. SVG previews are included in `diagrams/`.

## Limitations
This is a classroom demonstration, not production commerce software. Data is in memory, payment is simulated, and authentication/database persistence are not implemented.
