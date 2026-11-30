import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

# Insert two sample accounts
cursor.execute("DELETE FROM accounts")

cursor.execute(
    "INSERT INTO accounts VALUES (1, 'Ahmad', 1000)"
)
cursor.execute(
    "INSERT INTO accounts VALUES (2, 'Ali', 500)"
)

conn.commit()


# Function to display balances
def show_balances(title):
    print("\n" + title)
    cursor.execute("SELECT * FROM accounts")
    for account in cursor.fetchall():
        print(
            f"ID: {account[0]}, "
            f"Name: {account[1]}, "
            f"Balance: ${account[2]:.2f}"
        )


# Transfer function
def transfer(from_id, to_id, amount):

    try:
        # Start transaction
        conn.execute("BEGIN")

        if amount <= 0:
            raise ValueError("Amount must be positive!")

        # Check sender balance
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (from_id,)
        )
        sender = cursor.fetchone()

        if sender is None:
            raise ValueError("Sender account not found!")

        if sender[0] < amount:
            raise ValueError("Insufficient balance!")

        # Check receiver account
        cursor.execute(
            "SELECT id FROM accounts WHERE id = ?",
            (to_id,)
        )
        receiver = cursor.fetchone()

        if receiver is None:
            raise ValueError("Receiver account not found!")

        if from_id == to_id:
            raise ValueError("Cannot transfer to same account!")

        # Subtract money from sender
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_id)
        )

        if cursor.rowcount != 1:
            raise Exception("Failed to subtract money!")

        # Add money to receiver
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id)
        )

        if cursor.rowcount != 1:
            raise Exception("Failed to add money!")

        # Commit transaction
        conn.commit()
        print(f"\n${amount} transferred successfully!")

    except Exception as error:
        # Rollback transaction
        conn.rollback()
        print("\nTransaction failed:", error)
        print("Transaction rolled back!")


# Display balances before transfer
show_balances("Balances BEFORE Transfer:")

# Transfer $300 from Ahmad to Ali
transfer(1, 2, 300)

# Display balances after transfer
show_balances("Balances AFTER Transfer:")

# Close database connection
conn.close()