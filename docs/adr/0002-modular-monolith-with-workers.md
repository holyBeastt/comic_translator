# ADR-0002: Modular Monolith with Independent Processing Workers

- Status: Accepted
- Date: 2026-06-28

## Context

The project needs HTTP APIs, PostgreSQL transactions, asynchronous OCR, image processing, translation-provider calls, retries, and independent scaling of expensive workloads. It is also a personal/small-team learning project with a changing domain.

Running heavy AI work inside FastAPI requests would harm latency and reliability. Creating many microservices immediately would add deployment, networking, tracing, versioning, and consistency complexity before the product is validated.

## Decision

Use:

- one modular FastAPI backend codebase;
- one PostgreSQL source of truth;
- Celery with a Redis-compatible broker;
- independent API and worker processes/containers;
- explicit domain module boundaries and provider ports;
- temporary object storage for image bytes.

The API and worker may share internal Python domain/application packages, but they are deployed separately and do not share process memory.

## Alternatives considered

### Single FastAPI process with background tasks

Rejected for heavy OCR/translation because process restarts, resource isolation, retries, and scaling would be inadequate.

### Microservice per stage

Rejected initially because the small team and evolving workflow do not justify distributed-system overhead.

### Serverless function per stage

Deferred. It may suit selected lightweight stages later, but model startup, CPU/GPU requirements, timeout, local development, and orchestration need measurement first.

## Consequences

### Positive

- understandable codebase and deployment;
- API and workers scale independently;
- durable, testable state transitions;
- provider adapters remain replaceable;
- future extraction path exists.

### Negative

- shared code requires disciplined module boundaries;
- Celery/Redis add operational infrastructure;
- database may become a coordination bottleneck if poorly designed;
- duplicate task delivery requires idempotency.

## Extraction criteria

A module becomes a service only when evidence shows independent scaling, hardware, ownership, security isolation, or release cadence creates meaningful benefit.
