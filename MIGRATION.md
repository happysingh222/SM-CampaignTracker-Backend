# Database Migration Guide

This guide explains how to run database migrations for the Social Media Campaign Management API.

## Prerequisites

1. **Python dependencies installed**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment variable set**:
   Create a `.env` file in the root directory with:
   ```env
   DATABASE_URL=postgresql://postgres:password@host:port/database
   ```

## Running the Migration

### Method 1: Using Python Script (Recommended)

Simply run:
```bash
python migrate.py
```

**What it does:**
- Reads `migrations/init.sql`
- Connects to your PostgreSQL database
- Creates all tables, indexes, and extensions
- Shows success/error messages

**Expected output:**
```
🔌 Connecting to database...
✅ Connected successfully!
📝 Running migration...
✅ Migration completed successfully!
📊 Tables created: campaigns, posts, expenses
📊 Indexes created: idx_posts_campaign_id, idx_expenses_campaign_id, idx_campaigns_status
🔌 Database connection closed.
```

### Method 2: Using psql (PostgreSQL CLI)

If you have `psql` installed:

```bash
psql $DATABASE_URL -f migrations/init.sql
```

Or on Windows PowerShell:
```powershell
$env:DATABASE_URL = "postgresql://postgres:password@host:port/database"
psql $env:DATABASE_URL -f migrations/init.sql
```

### Method 3: Using Supabase Dashboard

1. Go to your Supabase project dashboard
2. Navigate to **SQL Editor**
3. Copy the contents of `migrations/init.sql`
4. Paste and run the SQL

### Method 4: Manual Execution

1. Open `migrations/init.sql`
2. Copy all SQL statements
3. Connect to your database using any PostgreSQL client
4. Execute the SQL statements

## What Gets Created

The migration creates:

### Tables
- **campaigns** - Stores campaign information
- **posts** - Stores post data linked to campaigns
- **expenses** - Stores expense records linked to campaigns

### Extensions
- **pgcrypto** - For UUID generation

### Indexes
- `idx_posts_campaign_id` - Index on posts.campaign_id
- `idx_expenses_campaign_id` - Index on expenses.campaign_id
- `idx_campaigns_status` - Index on campaigns.status

### Constraints
- Foreign keys with CASCADE delete
- Check constraints for budget and amount validation

## Troubleshooting

### Error: DATABASE_URL not set
**Solution:** Create a `.env` file with your database connection string.

### Error: Connection refused
**Solution:** 
- Check your database URL is correct
- Ensure your database is accessible
- For Supabase, check if your IP is whitelisted (or use connection pooling)

### Error: Extension already exists
**Solution:** This is normal - the migration uses `IF NOT EXISTS` so it's safe to run multiple times.

### Error: Table already exists
**Solution:** The migration uses `IF NOT EXISTS` so it's idempotent. You can run it multiple times safely.

## Verifying Migration

After running the migration, verify it worked:

```bash
# Using psql
psql $DATABASE_URL -c "\dt"

# Should show:
# campaigns
# posts  
# expenses
```

Or check in your database client/Supabase dashboard.

## Re-running Migration

The migration is **idempotent** - you can run it multiple times safely. It uses `IF NOT EXISTS` clauses, so it won't create duplicate tables or indexes.

## Next Steps

After migration:
1. ✅ Your database is ready
2. ✅ Start the API: `uvicorn app.main:app --reload`
3. ✅ Test endpoints at `http://localhost:8000/docs`

