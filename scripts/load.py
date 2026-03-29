import psycopg2

def load(df):
    conn = psycopg2.connect(
        host="sales-db.cgtkuwimyxb9.us-east-1.rds.amazonaws.com",
        database="sales_db",
        user="postgres",
        password="postgres123"
    )

    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
        INSERT INTO sales (order_id, customer, product, category, price, quantity, total_price, date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row["order_id"],
            row["customer"],
            row["product"],
            row["category"],
            row["price"],
            row["quantity"],
            row["total_price"],
            row["date"]
        ))

    conn.commit()
    conn.close()

    print("Data loaded into RDS")
