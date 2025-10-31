# CRM Celery + Celery Beat Setup

This setup enables weekly CRM reports that summarize total customers, total orders, and total revenue via GraphQL.

## 🧰 Requirements
- Redis server
- Django
- Celery
- Django Celery Beat

## ⚙️ Installation
1. **Install Redis**:
   ```bash
   sudo apt install redis-server
   sudo systemctl enable redis-server
   sudo systemctl start redis-server
