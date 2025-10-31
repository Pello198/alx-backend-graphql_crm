#!/usr/bin/env python3

import requests
from datetime import datetime, timedelta
import json

# GraphQL endpoint
GRAPHQL_URL = "http://localhost:8000/graphql"

# Calculate date range (last 7 days)
today = datetime.now()
week_ago = today - timedelta(days=7)

# GraphQL query
query = """
query GetRecentOrders($startDate: DateTime!, $endDate: DateTime!) {
  orders(orderDate_Gte: $startDate, orderDate_Lte: $endDate, status: "PENDING") {
    id
    customer {
      email
    }
  }
}
"""

# Prepare variables
variables = {
    "startDate": week_ago.isoformat(),
    "endDate": today.isoformat(),
}

try:
    # Make the GraphQL request
    response = requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": variables},
        headers={"Content-Type": "application/json"}
    )
    response.raise_for_status()

    data = response.json()

    if "errors" in data:
        raise Exception(f"GraphQL error: {data['errors']}")

    orders = data.get("data", {}).get("orders", [])

    # Log file path
    log_file = "/tmp/order_reminders_log.txt"

    with open(log_file, "a") as log:
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        for order in orders:
            order_id = order["id"]
            customer_email = order["customer"]["email"]
            log.write(f"{timestamp} Reminder sent for Order ID: {order_id}, Email: {customer_email}\n")

    print("Order reminders processed!")

except Exception as e:
    # Log any error
    with open("/tmp/order_reminders_log.txt", "a") as log:
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        log.write(f"{timestamp} ERROR: {str(e)}\n")
    print(f"Error: {e}")
