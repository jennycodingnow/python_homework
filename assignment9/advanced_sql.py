import sqlite3


#Task 1 : Find the total price of each of the first 5 orders
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

query_total = """
SELECT
    o.order_id,
    SUM(p.price * li.quantity) AS total_price
FROM orders o
JOIN line_items li
    ON o.order_id = li.order_id
JOIN products p
    ON li.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id
LIMIT 5;
"""
cursor.execute(query_total)
results = cursor.fetchall()
print("Total price of each of the first 5 orders: ")
for row in results:
    print(f"Order ID: {row[0]}, Total Price: {row[1]}")

cursor.close()
conn.close()


#Task 2 : For each customer, find the average price of their orders.
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

query_avg = """
SELECT 
    c.customer_name,
    AVG(sub.total_price) AS average_total_price
FROM customers c
LEFT JOIN (
    SELECT 
        o.customer_id AS customer_id_b,
        SUM(p.price * li.quantity) AS total_price
    FROM orders o
    JOIN line_items li
        ON o.order_id = li.order_id
    JOIN products p
        ON li.product_id = p.product_id
    GROUP BY o.order_id
) AS sub
    ON c.customer_id = sub.customer_id_b
GROUP BY c.customer_id;

"""

cursor.execute(query_avg)
results = cursor.fetchall()
print("Average price of each customer's orders: ")
for row in results:
    print(f"Customer Name: {row[0]}, Average Total Price: {row[1]}")

cursor.close()
conn.close()


#Task 3: Insert transaction base on data
with sqlite3.connect("../db/lesson.db") as conn: 
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    query_customer = """
        SELECT
            customer_id
        FROM
            customers
        WHERE customer_name="Perez and Sons";
    """

    query_product = """
        SELECT
            product_id, 
            product_name,
            price
        FROM 
            products
        ORDER BY price ASC
        LIMIT 5;
    """
    query_employee = """
        SELECT
            employee_id
        FROM
            employees
        WHERE first_name="Miranda" AND last_name="Harris";
    """

    cursor.execute(query_customer)
    results = cursor.fetchone()
    if results:
        customer_id = results[0]
        print("Customer's ID: ", customer_id)
    else:
        print("Customer not found.")
        

    cursor.execute(query_product)
    results = cursor.fetchall()
    product_ids = []
    for row in results:
        product_ids.append(row[0])
        print(f"Product ID: {row[0]}, Product Name: {row[1]}, Price: {row[2]}") 

    cursor.execute(query_employee)
    results = cursor.fetchone()
    if results:
        employee_id = results[0]
        print("Employee's ID: ", employee_id)
    else:
        print("Employee not found.")


    
    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date) 
        VALUES (?, ?, DATE('now')) 
        RETURNING order_id""", (customer_id, employee_id))
    
    result= cursor.fetchone()
    if result:
        order_id = result[0]
        print("New Order ID: ", order_id)
    else: 
        print("Failed to insert new order.")


    quantity = 10
    for product_id in product_ids:
        cursor.execute("""
            INSERT INTO line_items(order_id, product_id, quantity) 
            VALUES(?, ?, ?)""", (order_id, product_id, quantity))
        
        print(f"Inserted line item - Order ID: {order_id}, Product ID: {product_id}, Quantity: {quantity}")
    
    cursor.execute("""
        SELECT 
            li.line_item_id,
            li.quantity,
            p.product_name    
        FROM line_items li 
        JOIN products p ON li.product_id = p.product_id
        WHERE li.order_id = ?""", (order_id,))
    
    results = cursor.fetchall()
    for row in results:
        print(row)

#Task 4: Aggregation with HAVING
#Find all employees associated with more than 5 orders

    cursor.execute("""
        SELECT 
            e.employee_id,
            e.first_name, 
            e.last_name,
            COUNT(o.order_id) AS order_count
        FROM employees e
        JOIN orders o ON e.employee_id = o.employee_id
        GROUP BY e.employee_id
        HAVING COUNT(o.order_id) > 5;  
    """)

    results = cursor.fetchall()
    for row in results:
        print(row)

    cursor.close()

conn.close()
