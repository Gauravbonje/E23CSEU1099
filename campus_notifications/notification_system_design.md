# Campus Notification System Design

## Stage 1 — REST API Design

### APIs

#### Create Notification

POST /notifications

#### Get Notifications

GET /notifications

#### Mark Notification as Read

PATCH /notifications/{id}/read

#### Delete Notification

DELETE /notifications/{id}

#### Get Unread Count

GET /notifications/unread-count

---

## Stage 2 — Database Design

### Database Choice

PostgreSQL

### Notifications Table

- id
- student_id
- type
- title
- message
- is_read
- created_at
- priority_score

### Indexing Strategy

Composite index:
(student_id, is_read, created_at DESC)

---

## Stage 3 — Query Optimization

### Problem

Slow unread notification query over millions of rows.

### Solution

- Composite indexing
- Pagination
- Avoid SELECT \*
- Query caching

---

## Stage 4 — Scaling Strategy

### Techniques

- Redis caching
- Infinite scrolling
- Lazy loading
- WebSocket updates
- Background workers

---

## Stage 5 — Reliable Bulk Notification Delivery

### Problems in Existing Design

- Sequential email sending
- No retries
- Blocking architecture
- Failure inconsistency

### Proposed Solution

- Kafka / RabbitMQ queue
- Async workers
- Retry mechanism
- Dead Letter Queue
- Idempotency handling

---

## Stage 6 — Priority Inbox Algorithm

### Algorithm Used

Min Heap

### Complexity

O(n log k)

### Priority Factors

- Notification type
- Recency
- Importance
