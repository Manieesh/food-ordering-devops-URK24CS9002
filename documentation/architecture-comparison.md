# Architecture Comparison

| Dimension | Monolithic | Microservices | Microservices + Gateway |
|---|---|---|---|
| Deployment | One application | Each service independently | Services independently; gateway separately |
| Runtime boundary | One process | Multiple processes | Multiple processes plus gateway |
| Data | Shared in-process demo store | Each service owns its local demo state | Same service ownership; gateway routes requests |
| Scaling | Scale whole application | Scale selected services | Scale selected services and gateway |
| Fault isolation | Lower; process failure affects all modules | Better boundary isolation | Better isolation, gateway is an entry dependency |
| Complexity | Lower initially | Higher operational complexity | Adds routing and cross-cutting concerns |
| Best fit | Small systems and simple deployments | Large domains with independent team/scaling needs | Client-facing API abstraction for distributed services |

## Trade-offs
A monolith is straightforward to build, test and deploy, but modules share a release and runtime boundary. Microservices enable independent deployment and scaling, but require service discovery, network reliability, observability, distributed data management and automation. An API Gateway simplifies client access and centralizes cross-cutting concerns, but must be designed for high availability and must not become a bottleneck.

## Conclusion
Choose architecture based on domain size, team structure, scale, deployment needs and operational maturity—not because one style is universally superior. A modular monolith is often a sensible starting point; split services when independent ownership or scaling provides measurable value.
