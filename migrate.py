"""
Database migration script
Run this to initialize the database schema
"""
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def run_migration():
    """Run the database migration"""
    if not DATABASE_URL:
        print("❌ Error: DATABASE_URL environment variable is not set!")
        print("Please create a .env file with DATABASE_URL=postgresql://...")
        return
    
    # Read the migration file
    try:
        with open("migrations/init.sql", "r") as f:
            migration_sql = f.read()
    except FileNotFoundError:
        print("❌ Error: migrations/init.sql file not found!")
        return
    
    # Connect to database using connection string
    # psycopg2 accepts postgresql:// format
    try:
        print("🔌 Connecting to database...")
        conn = psycopg2.connect(DATABASE_URL)
        print("✅ Connected successfully!")
    except Exception as e:
        print(f"❌ Failed to connect to database: {e}")
        return
    
    try:
        with conn.cursor() as cur:
            # Execute migration (psycopg2 can handle multiple statements)
            print("📝 Running migration...")
            cur.execute(migration_sql)
        conn.commit()
        print("✅ Migration completed successfully!")
        print("📊 Tables created: campaigns, posts, expenses")
        print("📊 Indexes created: idx_posts_campaign_id, idx_expenses_campaign_id, idx_campaigns_status")
    except Exception as e:
        conn.rollback()
        print(f"❌ Migration failed: {e}")
        raise
    finally:
        conn.close()
        print("🔌 Database connection closed.")


if __name__ == "__main__":
    run_migration()

