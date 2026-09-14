# Enterprise Database Administration Platform (EDAP)

## Overview

Enterprise Database Administration Platform (EDAP) is a backend platform built using FastAPI and PostgreSQL to automate common database administration operations.

The platform provides centralized management for database monitoring, backup and recovery, query performance analysis, audit logging, and user access control.

The goal of EDAP is to reduce manual DBA effort by automating repetitive operational tasks while providing secure and auditable database administration capabilities.

---

## Features

### Authentication & Authorization

- JWT Authentication
- Role-Based Access Control (RBAC)
- Protected API Endpoints
- Token-based Access Management

### Database Registry

- Register databases
- View registered databases
- Delete databases
- Centralized database inventory

### Database Health Monitoring

- Connectivity validation
- Online/Offline status checks

### Database Metrics

- PostgreSQL version
- Database size
- Active connections
- Table statistics

### Backup Management

- Full database backups
- Backup metadata tracking
- Backup history management

### Disaster Recovery

- Database restoration from backups
- Recovery workflow automation

### Backup Scheduler

- Automated scheduled backups
- Background job execution

### Retention Policy

- Automatic cleanup of old backups
- Storage optimization

### Query Performance Analysis

- EXPLAIN ANALYZE integration
- Sequential Scan detection
- Index Scan detection
- Execution plan analysis

### Index Advisor

- Automatic index recommendations
- Query optimization suggestions

### Audit Logging

- Action tracking
- User activity monitoring
- Operational traceability

### Docker Support

- Dockerized deployment
- Docker Compose configuration

---

## Technology Stack

### Backend

- FastAPI
- Python 3.12

### Database

- PostgreSQL

### ORM

- SQLAlchemy

### Authentication

- JWT
- OAuth2

### Database Migration

- Alembic

### Containerization

- Docker
- Docker Compose

---

## Project Architecture

```mermaid
flowchart TD
    Client([Client<br/>Web · Mobile · CLI]) -->|HTTPS / REST| API

    subgraph API[FastAPI API Layer]
        Auth[Authentication]
        RBAC[RBAC]
        Reg[Database Registry]
        Backup[Backup Service]
        Restore[Restore Service]
        QA[Query Analyzer]
        Audit[Audit Logging]
    end

    API --> Service[Service Layer<br/>Business Logic & Orchestration]
    Service --> ORM[SQLAlchemy ORM<br/>Models · Migrations · Sessions]
    ORM --> DB[(PostgreSQL<br/>Primary Datastore)]
```

---

## Major Modules

### User Management

- Create users
- Manage roles
- Authentication

### Database Administration

- Database registration
- Health monitoring
- Metrics collection

### Backup Management

- Backup creation
- Backup scheduling
- Backup retention

### Performance Optimization

- Query analysis
- Index recommendations

### Compliance & Auditing

- Audit logs
- Action tracking

---

## API Modules

### Roles

```http
GET /roles
POST /roles
DELETE /roles/{id}
```

### Users

```http
GET /users
POST /users
```

### Authentication

```http
POST /auth/login
GET /auth/me
```

### Database Registry

```http
GET /databases
POST /databases
DELETE /databases/{id}
POST /databases/{id}/health-check
POST /databases/{id}/metrics
POST /databases/{id}/backup
```

### Backups

```http
GET /backups
GET /backups/{id}
POST /backups/{id}/restore
```

### Query Analysis

```http
POST /query-analysis/{database_id}
```

### Audit Logs

```http
GET /audit-logs
```

---

## Sample Workflow

1. Create Role
2. Create User
3. Login
4. Register Database
5. Perform Health Check
6. View Metrics
7. Create Backup
8. Restore Backup
9. Analyze Query
10. Review Audit Logs

---

## Future Enhancements

- MySQL Support
- Oracle Support
- SQL Server Support
- Web Dashboard
- Email Notifications
- Cloud Storage Backups
- Backup Encryption
- Multi-tenant Management

---

## Author

src

Enterprise Database Administration Platform (EDAP)

FastAPI | PostgreSQL | SQLAlchemy | JWT | Alembic | Docker
