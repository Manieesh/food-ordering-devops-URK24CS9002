# API Gateway and API Practices

## Gateway responsibility
The gateway offers a stable client-facing URL (`http://localhost:5000`) and forwards each `/api/<domain>` request to the matching service. Clients need not know the internal service ports. A gateway is also a natural place to add authentication, request IDs, rate limiting, observability, TLS termination and response aggregation; these production concerns are discussed but not fully implemented here.

## Routes
| Client route | Upstream |
|---|---|
| `/api/users` | `localhost:5001` |
| `/api/restaurants` | `localhost:5002` |
| `/api/menu` | `localhost:5003` |
| `/api/cart` | `localhost:5004` |
| `/api/orders` | `localhost:5005` |
| `/api/payments` | `localhost:5006` |
| `/api/tracking` | `localhost:5007` |
| `/api/deliveries` | `localhost:5008` |

## Good API practices
- Use nouns for resource paths and HTTP methods for actions.
- Return meaningful HTTP status codes and JSON error objects.
- Validate payload shape, numeric ranges and ownership at service boundaries.
- Keep secrets in environment variables; never commit credentials.
- Use authentication and authorization before exposing customer data.
- Add timeouts, retries with backoff and circuit breakers for remote calls.
- Add structured logs, correlation IDs, metrics and distributed tracing.
- Version public APIs and document contracts (for example with OpenAPI).
- Use persistent databases and migrations for durable data.
- Make payment and order creation idempotent in a real system.

## Demo limitation
The gateway is a lightweight reverse proxy. It does not authenticate users, rate-limit traffic, aggregate multiple services into one response or implement production-grade retry/circuit-breaker policies.
