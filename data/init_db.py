"""Initialize the SQLite database for the workshop."""
import sqlite3
from pathlib import Path

def init_database():
    """Create the database and users table."""
    # Get the database path
    db_path = Path(__file__).parent / "users.db"
    
    # Remove existing database if it exists
    if db_path.exists():
        db_path.unlink()
        print(f"🗑️  Removed existing database")
    
    # Create connection
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            username TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            website TEXT,
            company_name TEXT,
            city TEXT,
            zipcode TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    
    print("✅ Database initialized successfully!")
    print(f"📁 Location: {db_path}")
    print("📊 Tables created: users")
    print("\nDatabase schema:")
    print("  - id: INTEGER PRIMARY KEY")
    print("  - name: TEXT")
    print("  - username: TEXT")
    print("  - email: TEXT")
    print("  - phone: TEXT")
    print("  - website: TEXT")
    print("  - company_name: TEXT")
    print("  - city: TEXT")
    print("  - zipcode: TEXT")
    print("  - created_at: TIMESTAMP")


if __name__ == "__main__":
    init_database()
