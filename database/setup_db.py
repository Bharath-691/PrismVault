import sqlite3
import os

def init_db():
    # Force the path to create the database in the correct directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_dir = os.path.join(base_dir, 'database')
    os.makedirs(db_dir, exist_ok=True)
    
    db_path = os.path.join(db_dir, 'secure_vault.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create a confidential text assets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS confidential_projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT,
            secret_details TEXT
        )
    ''')
    
    # Populate mock data
    cursor.execute("DELETE FROM confidential_projects") # Clear old entries if any
    mock_data = [
        (1, 'Project Titan', 'The new propulsion engine blueprints use a high-yield fusion core designed to launch in late 2027.'),
        (2, 'Project Phoenix', 'Financial allocation records showing a strategic acquisition budget of 50 million dollars for next quarter.')
    ]
    cursor.executemany('INSERT INTO confidential_projects VALUES (?, ?, ?)', mock_data)
    
    conn.commit()
    conn.close()
    print("Database initiated and mock records added successfully.")

if __name__ == "__main__":
    init_db()