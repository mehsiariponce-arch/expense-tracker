from db import get_connection


class ExpenseTracker:

    def init_db(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            date DATE,
            description VARCHAR(255),
            amount DECIMAL(10,2)
        )
        """)

        conn.commit()
        cursor.close()
        conn.close()

    def add_expense(self, date, description, amount):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO expenses (date, description, amount)
        VALUES (%s, %s, %s)
        """, (date, description, amount))

        conn.commit()
        cursor.close()
        conn.close()

    def get_expenses(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM expenses ORDER BY id ASC")
        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        return rows

    def get_expenses(self, page=1, per_page=10):

        offset = (page - 1) * per_page

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT * FROM expenses
        ORDER BY id ASC 
        LIMIT %s OFFSET %s
        """

        cursor.execute(query, (per_page, offset))

        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        return rows


    def count_expenses(self):
 
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM expenses")

        total = cursor.fetchone()[0]

        cursor.close()
        conn.close()

        return total


    def update_expense(self, expense_id, date, description, amount):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE expenses
        SET date=%s, description=%s, amount=%s
        WHERE id=%s
        """

        cursor.execute(query, (date, description, amount, expense_id))
        conn.commit()

        cursor.close()
        conn.close()

    def delete_expense(self, expense_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM expenses WHERE id=%s",
            (expense_id,)
        )

        conn.commit()

        cursor.close()
        conn.close()

    def total(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT SUM(amount) FROM expenses")
        total = cursor.fetchone()[0] or 0

        cursor.close()
        conn.close()

        return total

