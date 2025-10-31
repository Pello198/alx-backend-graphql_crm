#!/bin/bash

# Path to the Django project directory (update if needed)
PROJECT_DIR="/path/to/your/django/project"

# Navigate to project directory
cd "$PROJECT_DIR" || exit 1

# Activate virtual environment (optional if you use one)
# source venv/bin/activate

# Run Django shell command to delete inactive customers
DELETED_COUNT=$(python3 manage.py shell -c "
from django.utils import timezone
from datetime import timedelta
from crm.models import Customer

cutoff_date = timezone.now() - timedelta(days=365)
deleted, _ = Customer.objects.filter(
    orders__isnull=True, created_at__lt=cutoff_date
).delete()
print(deleted)
")

# Log result with timestamp
echo \"[\$(date '+%Y-%m-%d %H:%M:%S')] Deleted \$DELETED_COUNT inactive customers\" >> /tmp/customer_cleanup_log.txt