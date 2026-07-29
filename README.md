# High-Concurrency E-Commerce Flash Sale & Inventory API

A high-performance, race-condition-proof backend service designed to handle massive traffic spikes during flash sales. Built using modern asynchronous Python tools, this system shields persistent databases from high-concurrency over-allocation by utilizing an in-memory transactional cache layer.

## 🚀 Key Architectural Strengths

* **Atomic Inventory Protection**: Leverages Redis single-threaded execution using atomic `DECRBY` operations to eliminate race conditions and prevent overselling items during heavy load spikes.
* **Database Offloading**: Intercepts requests at the caching layer; failed checkouts due to insufficient inventory never reach the persistent database, protecting disk I/O limits.
* **Modern Type-Safe Notation**: Implements SQLAlchemy 2.0 declarative mapping structures fully validated by type checkers (Pylance) to maintain clean object relations.
* **Robust Request Validation**: Employs Pydantic V2 schemas alongside global custom middleware handlers to gracefully catch data shape anomalies and return predictable JSON exceptions.

## 🛠️ Tech Stack & Infrastructure

* **Framework**: FastAPI (Asynchronous REST API)
* **ORM & Database**: SQLAlchemy 2.0 & SQLite
* **In-Memory Cache**: Redis 7 (Alpine Linux Distribution)
* **Testing Engine**: Pytest with FastAPI TestClient
* **Containerization**: Docker & Docker Compose

## ⚡ Concurrency Flow Design

1. **Product Ingestion**: When items are posted via `POST /products`, inventory counts are automatically synchronized as in-memory keys in Redis (`product:{id}:stock`).
2. **Order Shield**: Inbound transactions hitting `POST /orders` decrement the cache state natively.
3. **Fail-Safe Persistence**: Valid transactions are written downstream via SQLAlchemy sessions; any downstream operational failure triggers an automatic roll-back (`INCRBY`) on the corresponding Redis cache key. 


## 🔐 Security Updates

- **JWT Authentication**: All endpoints protected with access tokens
- **CORS Protection**: Only allows requests from specific frontend origins
- **Secrets Management**: Uses `.env` file for `SECRET_KEY` and other configs

## ⚙️ Setup & Run Locally

1.  **Clone the repo**
```bash
git clone https://github.com/StankovicWanche/flash_sale_api.git
cd flash_sale_api