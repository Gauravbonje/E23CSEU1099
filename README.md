# AffordMed Campus Evaluation Submission

## Overview

This project is a backend engineering submission developed for the AffordMed campus evaluation.

The implementation focuses on:

- REST API development
- Logging middleware integration
- Protected API consumption
- Dynamic Programming optimization
- OOP concepts
- System design reasoning
- Scalable notification prioritization

The project includes:

1. Vehicle Maintenance Scheduling System
2. Campus Notification System Design
3. Priority Inbox Optimization Engine

---

# Tech Stack

- Python
- FastAPI
- Requests
- Pydantic
- Uvicorn
- Heapq
- Dynamic Programming

---

# Project Structure

```text
affordmed-campus-eval/
│
├── logging_middleware/
│   ├── config.py
│   ├── logger.py
│   └── middleware.py
│
├── vehicle_scheduling/
│   ├── api_client.py
│   ├── app.py
│   ├── models.py
│   ├── scheduler.py
│   ├── utils.py
│   └── screenshots/
│
├── campus_notifications/
│   ├── notification_system_design.md
│   └── stage6_priority_inbox.py
│
├── logs/
├── requirements.txt
├── README.md
└── .env
```

---

# Vehicle Maintenance Scheduling System

## Objective

The system optimizes vehicle maintenance scheduling by selecting maintenance tasks with the highest possible impact under limited mechanic-hour constraints.

---

# Optimization Strategy

The scheduling system uses Dynamic Programming based Knapsack Optimization.

Objective Function:

Maximize total maintenance impact:

```
maximize Σ Impact_i
```

Constraint:

```
Σ Duration_i <= TotalMechanicHours
```

---

# Features

- Protected API integration
- Token-based authentication
- Depot and vehicle task retrieval
- Dynamic Programming optimization
- Graceful timeout handling
- Structured logging
- FastAPI endpoints

---

# API Endpoints

## Root Endpoint

```http
GET /
```

Returns API health status.

---

## Data Endpoint

```http
GET /data
```

Returns:

- depots
- maintenance tasks
- total task counts

---

## Optimization Endpoint

```http
GET /optimize
```

Returns:

- optimized maintenance schedule
- maximum achievable impact
- selected tasks
- mechanic-hour utilization

---

# Logging Middleware

A reusable custom logging middleware was implemented to satisfy the evaluation requirement.

Features:

- Structured logging
- Request tracking
- API observability
- Failure-safe logging
- Timeout handling

Example:

```python
Log(
    "backend",
    "info",
    "api",
    "Fetched depots successfully"
)
```

---

# Campus Notification System Design

The notification system design includes:

- REST API architecture
- PostgreSQL schema design
- Query optimization
- Indexing strategy
- Redis caching strategy
- Async notification delivery
- Queue-based processing
- Reliable retry handling

---

# Stage 6 — Priority Inbox

A scalable priority inbox engine was implemented using a Min Heap.

Complexity:

```text
O(n log k)
```

Priority Factors:

- notification type
- recency
- importance

---

# Error Handling

The system gracefully handles:

- API failures
- timeout scenarios
- logging failures
- unavailable external services

without crashing the backend server.

---

# Setup Instructions

## Create Virtual Environment

```bash
python3 -m venv venv
```

---

## Activate Environment

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run FastAPI Server

```bash
uvicorn vehicle_scheduling.app:app --reload
```

---

# Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

---

# Screenshots

Screenshots for:

- API responses
- optimization results
- logging middleware
- terminal outputs
- project structure

are included inside the screenshots folder.

---

# Complexity Analysis

## Vehicle Scheduler

Time Complexity:

```text
O(n * H)
```

Where:

- n = number of tasks
- H = total mechanic hours

---

## Priority Inbox

Time Complexity:

```text
O(n log k)
```

Where:

- n = total notifications
- k = top notifications required

---

# Future Improvements

- Redis caching
- Background workers
- Kafka/RabbitMQ integration
- Real-time WebSocket notifications
- Distributed logging
- PostgreSQL persistence
- Docker containerization

---

# Author

Gaurav Yadav

GitHub:
https://github.com/Gauravbonje
