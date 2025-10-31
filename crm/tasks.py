from celery import shared_task
import requests
from datetime import datetime

@shared_task
def generate_crm_report():
    """
    Weekly CRM report task.
    Fetches total customers, orders, and revenue via GraphQL.
    Logs the result to /tmp/crm_report_log.txt
    """
    graphql_url = "http://localhost:8000/graphql"
    log_file = "/tmp/crm_report_log.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    query = """
    query {
      totalCustomers
      totalOrders
      totalRevenue
    }
    """

    try:
        response = requests.post(
            graphql_url,
            json={"query": query},
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        report = data.get("data", {})

        total_customers = report.get("totalCustomers", 0)
        total_orders = report.get("totalOrders", 0)
        total_revenue = report.get("totalRevenue", 0.0)

        log_message = (
            f"{timestamp} - Report: {total_customers} customers, "
            f"{total_orders} orders, {total_revenue} revenue\n"
        )

        with open(log_file, "a") as log:
            log.write(log_message)

    except Exception as e:
        with open(log_file, "a") as log:
            log.write(f"{timestamp} - ERROR: {str(e)}\n")
