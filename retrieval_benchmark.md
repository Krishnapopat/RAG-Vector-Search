# Retrieval Strategy Benchmark

**Strategy A** — Raw Vector Search: embed the query directly.
**Strategy B** — AI-Enhanced Retrieval: mock GenerativeModel expands the query, then embed.

---

## Query: *"How does the system handle peak load?"*

### Strategy A — Raw Vector Search

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.5592 | During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circuit breakers are activated when error rates exceed 5% within a 60-second window. The system automatically sheds non-critical traffic and prioritises health-check endpoints. |
| 2 | 0.4387 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases. |
| 3 | 0.347 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier. |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** How does the system manage high traffic and peak concurrent user load, including auto-scaling policies, rate limiting, circuit breakers, load balancing strategies, request queuing, and backpressure mechanisms to prevent service overload and ensure reliability under stress?

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.6646 | During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circuit breakers are activated when error rates exceed 5% within a 60-second window. The system automatically sheds non-critical traffic and prioritises health-check endpoints. |
| 2 | 0.5431 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases. |
| 3 | 0.5424 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies. |

---

## Query: *"What caching strategy is used?"*

### Strategy A — Raw Vector Search

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.7076 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier. |
| 2 | 0.3753 | The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces the overhead of new connections under high concurrency scenarios. Write operations go to the primary; reads are load-balanced across replicas. |
| 3 | 0.3436 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases. |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** What caching strategy and technology is employed, such as Redis or Memcached, including cache invalidation policies, TTL configurations, write-through or write-behind approaches, and how the system handles cache misses and consistency under concurrent writes?

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.8175 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier. |
| 2 | 0.4395 | The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces the overhead of new connections under high concurrency scenarios. Write operations go to the primary; reads are load-balanced across replicas. |
| 3 | 0.3372 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies. |

---

## Query: *"How is observability implemented?"*

### Strategy A — Raw Vector Search

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.3921 | Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distributed tracing. Alerts are routed through PagerDuty for on-call escalations. Service Level Objectives (SLOs) are defined for p99 latency and error rate. |
| 2 | 0.1879 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier. |
| 3 | 0.1452 | Deployment uses a blue-green strategy. Traffic is shifted gradually using a canary rollout over 30 minutes, monitored by error rate and p99 latency SLOs. Automated rollback triggers if error rate exceeds 1% during the canary window. |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** How is observability and monitoring implemented across the system, including metrics collection tools like Prometheus, log aggregation with Loki or Elasticsearch, distributed tracing with Jaeger or Zipkin, alerting workflows, SLO tracking, and on-call escalation processes?

| Rank | Score | Retrieved Chunk |
|------|-------|-----------------|
| 1 | 0.7638 | Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distributed tracing. Alerts are routed through PagerDuty for on-call escalations. Service Level Objectives (SLOs) are defined for p99 latency and error rate. |
| 2 | 0.4503 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies. |
| 3 | 0.4033 | Data ingestion pipelines use Apache Kafka for event streaming. Consumers process messages in parallel using consumer groups, and backpressure mechanisms automatically slow producers when consumer lag exceeds defined thresholds. Dead-letter queues capture failed messages for later reprocessing. |

---

## JSON Report

```json
[
  {
    "query": "How does the system handle peak load?",
    "strategy_a": {
      "method": "Raw Vector Search",
      "results": [
        {
          "rank": 1,
          "score": 0.5592,
          "chunk": "During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circuit breakers are activated when error rates exceed 5% within a 60-second window. The system automatically sheds non-critical traffic and prioritises health-check endpoints."
        },
        {
          "rank": 2,
          "score": 0.4387,
          "chunk": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases."
        },
        {
          "rank": 3,
          "score": 0.347,
          "chunk": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier."
        }
      ]
    },
    "strategy_b": {
      "method": "Query Expansion + Vector Search",
      "expanded_query": "How does the system manage high traffic and peak concurrent user load, including auto-scaling policies, rate limiting, circuit breakers, load balancing strategies, request queuing, and backpressure mechanisms to prevent service overload and ensure reliability under stress?",
      "results": [
        {
          "rank": 1,
          "score": 0.6646,
          "chunk": "During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circuit breakers are activated when error rates exceed 5% within a 60-second window. The system automatically sheds non-critical traffic and prioritises health-check endpoints."
        },
        {
          "rank": 2,
          "score": 0.5431,
          "chunk": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases."
        },
        {
          "rank": 3,
          "score": 0.5424,
          "chunk": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies."
        }
      ]
    }
  },
  {
    "query": "What caching strategy is used?",
    "strategy_a": {
      "method": "Raw Vector Search",
      "results": [
        {
          "rank": 1,
          "score": 0.7076,
          "chunk": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier."
        },
        {
          "rank": 2,
          "score": 0.3753,
          "chunk": "The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces the overhead of new connections under high concurrency scenarios. Write operations go to the primary; reads are load-balanced across replicas."
        },
        {
          "rank": 3,
          "score": 0.3436,
          "chunk": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottlenecks before production deploys. Results are compared against SLO thresholds and tracked across releases."
        }
      ]
    },
    "strategy_b": {
      "method": "Query Expansion + Vector Search",
      "expanded_query": "What caching strategy and technology is employed, such as Redis or Memcached, including cache invalidation policies, TTL configurations, write-through or write-behind approaches, and how the system handles cache misses and consistency under concurrent writes?",
      "results": [
        {
          "rank": 1,
          "score": 0.8175,
          "chunk": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier."
        },
        {
          "rank": 2,
          "score": 0.4395,
          "chunk": "The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces the overhead of new connections under high concurrency scenarios. Write operations go to the primary; reads are load-balanced across replicas."
        },
        {
          "rank": 3,
          "score": 0.3372,
          "chunk": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies."
        }
      ]
    }
  },
  {
    "query": "How is observability implemented?",
    "strategy_a": {
      "method": "Raw Vector Search",
      "results": [
        {
          "rank": 1,
          "score": 0.3921,
          "chunk": "Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distributed tracing. Alerts are routed through PagerDuty for on-call escalations. Service Level Objectives (SLOs) are defined for p99 latency and error rate."
        },
        {
          "rank": 2,
          "score": 0.1879,
          "chunk": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is enforced as a fallback to prevent stale data from persisting indefinitely. Redis Cluster mode is used for horizontal scaling of the cache tier."
        },
        {
          "rank": 3,
          "score": 0.1452,
          "chunk": "Deployment uses a blue-green strategy. Traffic is shifted gradually using a canary rollout over 30 minutes, monitored by error rate and p99 latency SLOs. Automated rollback triggers if error rate exceeds 1% during the canary window."
        }
      ]
    },
    "strategy_b": {
      "method": "Query Expansion + Vector Search",
      "expanded_query": "How is observability and monitoring implemented across the system, including metrics collection tools like Prometheus, log aggregation with Loki or Elasticsearch, distributed tracing with Jaeger or Zipkin, alerting workflows, SLO tracking, and on-call escalation processes?",
      "results": [
        {
          "rank": 1,
          "score": 0.7638,
          "chunk": "Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distributed tracing. Alerts are routed through PagerDuty for on-call escalations. Service Level Objectives (SLOs) are defined for p99 latency and error rate."
        },
        {
          "rank": 2,
          "score": 0.4503,
          "chunk": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal Pod Autoscalers (HPA) based on CPU and memory thresholds. Services communicate via gRPC internally and REST externally, with an Istio service mesh managing traffic policies."
        },
        {
          "rank": 3,
          "score": 0.4033,
          "chunk": "Data ingestion pipelines use Apache Kafka for event streaming. Consumers process messages in parallel using consumer groups, and backpressure mechanisms automatically slow producers when consumer lag exceeds defined thresholds. Dead-letter queues capture failed messages for later reprocessing."
        }
      ]
    }
  }
]
```