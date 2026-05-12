# Retrieval Strategy Benchmark

**Strategy A** — Raw Vector Search: embed the query directly.
**Strategy B** — AI-Enhanced Retrieval: mock GenerativeModel expands the query, then embed.

---

## Query: *"How does the system handle peak load?"*

### Strategy A — Raw Vector Search

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.5592 | During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circ... |
| 2 | 0.4387 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl... |
| 3 | 0.347 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ... |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** How does the system manage high traffic and peak concurrent user load, including auto-scaling policies, rate limiting, circuit breakers, load balancing strategies, request queuing, and backpressure mechanisms to prevent service overload and ensure reliability under stress?

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.6646 | During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circ... |
| 2 | 0.5431 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl... |
| 3 | 0.5424 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ... |

---

## Query: *"What caching strategy is used?"*

### Strategy A — Raw Vector Search

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.7076 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ... |
| 2 | 0.3753 | The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces... |
| 3 | 0.3436 | Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl... |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** What caching strategy and technology is employed, such as Redis or Memcached, including cache invalidation policies, TTL configurations, write-through or write-behind approaches, and how the system handles cache misses and consistency under concurrent writes?

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.8175 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ... |
| 2 | 0.4395 | The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces... |
| 3 | 0.3372 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ... |

---

## Query: *"How is observability implemented?"*

### Strategy A — Raw Vector Search

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.3921 | Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distribute... |
| 2 | 0.1879 | The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ... |
| 3 | 0.1452 | Deployment uses a blue-green strategy. Traffic is shifted gradually using a canary rollout over 30 minutes, monitored by... |

### Strategy B — Query Expansion + Vector Search

> **Expanded query:** How is observability and monitoring implemented across the system, including metrics collection tools like Prometheus, log aggregation with Loki or Elasticsearch, distributed tracing with Jaeger or Zipkin, alerting workflows, SLO tracking, and on-call escalation processes?

| Rank | Score | Chunk Preview |
|------|-------|---------------|
| 1 | 0.7638 | Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distribute... |
| 2 | 0.4503 | The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ... |
| 3 | 0.4033 | Data ingestion pipelines use Apache Kafka for event streaming. Consumers process messages in parallel using consumer gro... |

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
          "chunk_preview": "During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circ..."
        },
        {
          "rank": 2,
          "score": 0.4387,
          "chunk_preview": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl..."
        },
        {
          "rank": 3,
          "score": 0.347,
          "chunk_preview": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ..."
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
          "chunk_preview": "During peak load, the API gateway applies rate limiting and request queuing to prevent downstream service overload. Circ..."
        },
        {
          "rank": 2,
          "score": 0.5431,
          "chunk_preview": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl..."
        },
        {
          "rank": 3,
          "score": 0.5424,
          "chunk_preview": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ..."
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
          "chunk_preview": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ..."
        },
        {
          "rank": 2,
          "score": 0.3753,
          "chunk_preview": "The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces..."
        },
        {
          "rank": 3,
          "score": 0.3436,
          "chunk_preview": "Load testing is conducted using Locust. Ramp-up tests simulate 10,000 concurrent users over 10 minutes to identify bottl..."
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
          "chunk_preview": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ..."
        },
        {
          "rank": 2,
          "score": 0.4395,
          "chunk_preview": "The database tier uses PostgreSQL with read replicas in each availability zone. Connection pooling via PgBouncer reduces..."
        },
        {
          "rank": 3,
          "score": 0.3372,
          "chunk_preview": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ..."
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
          "chunk_preview": "Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distribute..."
        },
        {
          "rank": 2,
          "score": 0.1879,
          "chunk_preview": "The caching layer uses Redis with a write-through strategy. Cache invalidation is event-driven; a TTL of 300 seconds is ..."
        },
        {
          "rank": 3,
          "score": 0.1452,
          "chunk_preview": "Deployment uses a blue-green strategy. Traffic is shifted gradually using a canary rollout over 30 minutes, monitored by..."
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
          "chunk_preview": "Observability is handled by a combination of Prometheus for metrics, Loki for log aggregation, and Jaeger for distribute..."
        },
        {
          "rank": 2,
          "score": 0.4503,
          "chunk_preview": "The system uses a microservices architecture deployed on Kubernetes. Each service scales independently using Horizontal ..."
        },
        {
          "rank": 3,
          "score": 0.4033,
          "chunk_preview": "Data ingestion pipelines use Apache Kafka for event streaming. Consumers process messages in parallel using consumer gro..."
        }
      ]
    }
  }
]
```