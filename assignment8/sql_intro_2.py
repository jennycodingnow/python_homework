# Task 5
import pandas as pd
import sqlite3

try: 
    with  sqlite3.connect("../db/lesson.db") as conn: 
        print("Connected successfully.")
        sql_query = """
                SELECT l.line_item_id, l.quantity, p.product_id, p.product_name, p.price 
                FROM line_items l
                JOIN products p 
                ON l.product_id = p.product_id           
                """
        df = pd.read_sql_query(sql_query, conn)
        print("\nQuery result (First 5 lines):")
        print(df.head(5))

        df["total"] = df["quantity"] * df["price"]
        print("\nData with total column (First 5 lines):")
        print(df.head(5))

        grouped_df = df.groupby("product_id").agg({
            "line_item_id": "count", "total": "sum", "product_name": "first"}).reset_index()
        print("\nGrouped Summary (First 5 lines):")
        print(grouped_df.head(5))

        sorted_df = grouped_df.sort_values(by="product_name", ascending=True)
        print("\nFinal Summary sorted by product_name (First 5 lines):")
        print(sorted_df.head(5))

        sorted_df.to_csv("order_summary.csv", index=False)
        print("\nData saved to order_summary.csv successfully.")


except sqlite3.Error as e:
    print(f"Connection failed. An error occurred: {e}")

finally:
    if 'conn' in locals():
        conn.close()
        print("Connection closed successfully.")

verify_saved_df = pd.read_csv("order_summary.csv")
print("\nVerified DataFrame saved (First 5 lines):")
print(verify_saved_df.head(5))