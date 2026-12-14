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
Open http://localhost:3000. The monolith owns users, restaurants, menu, cart, orders, payments and delivery in one process.

## 2. Run microservices
Open a terminal in `microservices`, then:
```bash
npm install
npm run start:all
```
Open http://localhost:5173. Service ports:

| Service | Port | Base path |
|---|---:|---|
| User | 5001 | `/api/users` |
| Restaurant | 5002 | `/api/restaurants` |
| Menu | 5003 | `/api/menu` |
| Cart | 5004 | `/api/cart` |
| Order | 5005 | `/api/orders` |
| Payment | 5006 | `/api/payments` |
| Tracking | 5007 | `/api/tracking` |
| Delivery | 5008 | `/api/deliveries` |

Stop all processes with Ctrl+C. In-memory state is local to each service.

## 3. Run the API gateway
Start the eight services as above. In another terminal:
```bash
cd api-gateway
npm install
npm start
```
Gateway: http://localhost:5000. It forwards the domain API paths to the corresponding service. Gateway health: `GET /health`.

## API examples
```bash
curl http://localhost:5000/health
curl http://localhost:5000/api/restaurants
curl http://localhost:5000/api/menu
curl -X POST http://localhost:5000/api/orders -H 'Content-Type: application/json' -d '{"customerId":"U100","items":[{"itemId":"M101","name":"Classic Burger","quantity":2,"price":149}],"total":298}'
```

## Draw.io diagrams
Open any `.drawio` file in https://app.diagrams.net (File → Open From → Device). Editable Draw.io XML sources and matching SVG previews are included in `diagrams/`.

## Suggested demonstration
1. Start the monolith and create an order.
2. Explain that all domain modules deploy together and share one process/database boundary.
3. Start the eight services and show that each owns a separate process and port.
4. Start the gateway and demonstrate one stable client endpoint routing to multiple services.
5. Compare deployment, scaling, fault isolation, operational complexity and data ownership.

## Repository layout
```text
monolithic/                 Single Express app + browser UI
microservices/              Eight services + browser UI
api-gateway/                Express reverse-proxy gateway
diagrams/                   Editable Draw.io files + SVG previews
documentation/              Problem statement, API practices, comparison
```## Diagrams

The Draw.io files are editable in https://app.diagrams.net. PNG exports are embedded below so the architecture flows are visible directly on GitHub.

[DevOps workflow — editable Draw.io](diagrams/devops-workflow.drawio)

![Monolithic architecture](diagrams/monolithic-architecture.png)

![Monolithic architecture](diagrams/monolithic-architecture.png)
[Editable monolithic architecture](diagrams/monolithic-architecture.drawio)

![Microservices architecture](diagrams/microservices-architecture.png)
[Editable microservices architecture](diagrams/microservices-architecture.drawio)

![API Gateway architecture](diagrams/api-gateway-architecture.png)
[Editable API Gateway architecture](diagrams/api-gateway-architecture.drawio)

## Suggested demonstration
1. Start the monolith and create an order.
2. Explain that all domain modules deploy together and share one process/database boundary.
3. Start the eight services and show that each owns a separate process and port.
4. Start the gateway and demonstrate one stable client endpoint routing to multiple services.
5. Compare deployment, scaling, fault isolation, operational complexity and data ownership.

## Repository layout
```text
monolithic/                 Single Express app + browser UI
microservices/              Eight services + browser UI
api-gateway/                Express reverse-proxy gateway
diagrams/                   Editable Draw.io files + SVG previews
documentation/              Problem statement, API practices, comparison
```


## 4. Run the Flask monolithic assignment application

The assignment-specific Flask implementation is available in `flask-monolithic/`. It preserves the original Node.js monolith, microservices and API Gateway implementations above.

```bash
cd flask-monolithic
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. This version uses Flask with a shared SQLite database and covers all eight required modules. See [Flask application README](flask-monolithic/README.md), [architecture explanation](flask-monolithic/documentation/architecture-explanation.md) and [architecture diagram](flask-monolithic/diagrams/monolithic-architecture.svg).

> The Flask version is the assignment implementation. The existing Node.js versions remain as the separate DevOps architecture-comparison work.
