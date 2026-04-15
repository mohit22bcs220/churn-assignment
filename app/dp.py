import psycopg2

def get_connection():
    return psycopg2.connect(
        host="db",
        database="churn",
        user="postgres",
        password="postgres"
    )