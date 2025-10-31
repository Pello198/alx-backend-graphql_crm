import requests
from datetime import datetime

def log_crm_heartbeat():
    """
    Logs a heartbeat message every 5 minutes to confirm the CRM's health.
    Optionally verifies GraphQL endpoint responsiveness.
    """
    log_file = "/tmp/crm_heartbeat_log.txt"
    timestamp = datetime.now().strftime("%d/%m/%Y-%H:%M:%S")
    message = f"{timestamp} CRM is alive"

    # Optional: Check GraphQL "hello" field
    try:
        response = requests.post(
            "http://localhost:8000/graphql",
            json={"query": "{ hello }"},
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            if "data" in data and "hello" in data["data"]:
                message += f" | GraphQL says: {data['data']['hello']}"
            else:
                message += " | GraphQL response invalid"
        else:
            message += f" | GraphQL request failed ({response.status_code})"
    except Exception as e:
        message += f" | GraphQL check error: {e}"

    # Append to the log file
    with open(log_file, "a") as log:
        log.write(message + "\n")
def update_low_stock():
    """
    Runs every 12 hours to restock low-stock products using a GraphQL mutation.
    Logs updated products and their new stock levels.
    """
    graphql_url = "http://localhost:8000/graphql"
    log_file = "/tmp/low_stock_updates_log.txt"
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")

    mutation = """
    mutation {
      updateLowStockProducts {
        success
        message
        updatedProducts {
          id
          name
          stock
        }
      }
    }
    """

    try:
        response = requests.post(
            graphql_url,
            json={"query": mutation},
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        result = data.get("data", {}).get("updateLowStockProducts", {})

        success = result.get("success")
        message = result.get("message")
        updated_products = result.get("updatedProducts", [])

        with open(log_file, "a") as log:
            log.write(f"{timestamp} {message}\n")
            if success and updated_products:
                for product in updated_products:
                    log.write(
                        f"    - {product['name']} (new stock: {product['stock']})\n"
                    )

    except Exception as e:
        with open(log_file, "a") as log:
            log.write(f"{timestamp} ERROR: {str(e)}\n")
