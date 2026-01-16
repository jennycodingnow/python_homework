import sqlite3

#Task 3
#functions to add data to tables

def add_publisher(cursor, name):
    try:
        cursor.execute("INSERT INTO Publishers (name) VALUES (?)", (name,))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")
    except sqlite3.Error as e:
        print(f"Error during insert: {e}")

    try:
        cursor.execute("SELECT publisher_id FROM Publishers WHERE name = ?", (name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except sqlite3.Error as e:
        print(f"An error occurred while adding publisher {name}: {e}")
        return None
    


def add_magazine(cursor, name, publisher_id):
    try:
        cursor.execute("INSERT INTO Magazines (name, publisher_id) VALUES (?, ?)", (name, publisher_id))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")
    except sqlite3.Error as e:
        print(f"Error during insert: {e}")

    try:
        cursor.execute("SELECT magazine_id FROM Magazines WHERE name = ?", (name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except sqlite3.Error as e:
        print(f"An error occurred while adding magazine {name}: {e}")
        return None


def add_subscriber(cursor, name, address):
    try: 
        cursor.execute("SELECT subscriber_id FROM Subscribers WHERE name = ? AND address = ?", (name, address))
        result = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"An error occurred while checking for existing subscriber: {e}")
        return None

    if result:
        print(f"Subscriber {name} at {address} is already in the database.")
        return result[0]
    else:
        # Insert subscriber if they do not exist
        try:
            cursor.execute("INSERT INTO Subscribers (name, address) VALUES (?, ?)", (name, address))
            print(f"Subscriber added: {name} : {address}")
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"An error occurred while adding subscriber {name}: {e}")
            return None


def add_subscription(cursor, expiration_date, subscriber_id, magazine_id):
    try: 
        cursor.execute("SELECT subscription_id FROM Subscriptions WHERE subscriber_id = ? AND magazine_id = ?", (subscriber_id, magazine_id))
        result = cursor.fetchone()

    except sqlite3.Error as e:
        print(f"An error occurred while checking for existing subscription: {e}")
        return None

    if result:
        print(f"Subscription for subscriber ID {subscriber_id} to magazine ID {magazine_id} already exists.")
        return result[0]
    else:
        try:
            cursor.execute("INSERT INTO Subscriptions (expiration_date, subscriber_id, magazine_id) VALUES (?, ?, ?)", (expiration_date, subscriber_id, magazine_id))
            print(f"Subscription added: Subscriber ID {subscriber_id} to Magazine ID {magazine_id}")
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"An error occurred while adding subscription: {e}")
            return None


#Task 1
# Connect to a new SQLite database and close the connection
try: 
    with  sqlite3.connect("../db/magazines.db") as conn: 
        print("Database created and connected successfully.")
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()
        
        # Task 2
        # Create tables
        try: 
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Publishers (
                    publisher_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE
                )
            """)
        except sqlite3.Error as e:
            print(f"An error occurred while creating Publishers table: {e}")

        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Magazines (
                    magazine_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE,
                    publisher_id INTEGER NOT NULL,
                    FOREIGN KEY (publisher_id) REFERENCES Publishers(publisher_id)
                )
            """)
        except sqlite3.Error as e:
            print(f"An error occurred while creating Magazines table: {e}")

        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Subscribers (
                    subscriber_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    address TEXT NOT NULL       
                )
            """)
        except sqlite3.Error as e:
            print(f"An error occurred while creating Subscribers table: {e}")

        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Subscriptions (
                    subscription_id INTEGER PRIMARY KEY,
                    expiration_date TEXT NOT NULL,
                    subscriber_id INTEGER NOT NULL,
                    magazine_id INTEGER NOT NULL,
                    FOREIGN KEY (subscriber_id) REFERENCES Subscribers (subscriber_id),
                    FOREIGN KEY (magazine_id) REFERENCES Magazines (magazine_id),
                    UNIQUE (subscriber_id, magazine_id)
                    
                )
            """)
        except sqlite3.Error as e:
            print(f"An error occurred while creating Subscriptions table: {e}")


        # Insert sample data into tables
        today_id = add_publisher(cursor, 'Today Publishing')
        daily_id = add_publisher(cursor, 'Daily Media')
        future_id = add_publisher(cursor, 'Future Press')

        tech_id = add_magazine(cursor, 'Tech Tomorrow', today_id)
        health_id = add_magazine(cursor, 'Health Goals', daily_id)
        travel_id = add_magazine(cursor, 'Travel Sources', future_id)

        john_id = add_subscriber(cursor, 'John Dan', '123 Fillmore St')
        sara_id = add_subscriber(cursor, 'Sara Lee', '456 Oak Ave')
        mike_id = add_subscriber(cursor, 'Mike Strong', '789 Pine Rd')

        add_subscription(cursor, '2025-12-31', john_id, tech_id)
        add_subscription(cursor, '2024-06-30', sara_id, health_id)
        add_subscription(cursor, '2025-03-15', mike_id, travel_id)

        conn.commit()
        print("All data inserted successfully.")

        #Task 4
        try: 
            cursor.execute("""SELECT * FROM Subscribers""")
            result = cursor.fetchall()
            if result: 
                print("\nAll Subscribers:")
                for row in result:
                    print(row)
            else: 
                print("\nNo subscribers found.")
        except sqlite3.Error as e:
            print(f"An error occurred while fetching Subscribers: {e}")

        try: 
            cursor.execute("""
                SELECT name 
                FROM Magazines
                ORDER BY name ASC
            """)
            result = cursor.fetchall()
            if result:
                print("\nMagazines (sorted by name): ")
                for row in result:
                    print(row)        
            else:
                print("\nNo magazines found.")
        except sqlite3.Error as e:
            print(f"An error occurred while fetching Magazines: {e}")

        try: 
            publisher_to_find = 'Daily Media'
            cursor.execute("""
                SELECT m.name
                FROM Publishers p
                JOIN Magazines m 
                    ON m.publisher_id = p.publisher_id
                WHERE p.name = ?""", (publisher_to_find,))
            result = cursor.fetchall()
            if result:
                print(f"\nMagazines published by '{publisher_to_find}': ")
                for row in result:
                    print(row)
            else:
                print(f"\nNo magazines found for publisher '{publisher_to_find}'.")
        except sqlite3.Error as e:
            print(f"An error occurred while fetching Magazines by publisher: {e}")


except sqlite3.Error as e:
    print(f"Connection failed. An error occurred: {e}")

finally:
    if 'conn' in locals():
        conn.close()
        print("Connection closed successfully.")