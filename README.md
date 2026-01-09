# Social Media Campaign Management API

A FastAPI-based REST API for managing social media campaigns, posts, and expenses using PostgreSQL (Supabase).

## Features

- ✅ Campaign Management (CRUD operations)
- ✅ Post Management (CRUD operations)
- ✅ Expense Tracking (Create, Read, Delete)
- ✅ Dashboard Analytics (Summary and Campaign Spend)

## Tech Stack

- **FastAPI** - Modern, fast web framework
- **PostgreSQL** - Database (Supabase)
- **psycopg2** - PostgreSQL adapter for Python
- **Pydantic** - Data validation

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=postgresql://postgres:SCeT7ynvjVxV2tt1mU%26H@db.olkjpofcuvvaaezwplrd.supabase.co:5432/postgres
```

**Note:** If your password contains special characters like `&`, you may need to URL encode them (e.g., `&` becomes `%26`). The example above shows the encoded version.

### 3. Run Database Migration

Execute the migration script to create tables:

```bash
python migrate.py
```

**Alternative methods:**
- Using psql: `psql $DATABASE_URL -f migrations/init.sql`
- Using Supabase Dashboard: Copy SQL from `migrations/init.sql` and run in SQL Editor

**Note:** The migration is idempotent (safe to run multiple times). See `MIGRATION.md` for detailed instructions.

### 4. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Campaigns

- `POST /campaigns` - Create a new campaign
- `GET /campaigns` - Get all campaigns
- `GET /campaigns/{campaign_id}` - Get campaign by ID
- `PUT /campaigns/{campaign_id}` - Update campaign
- `DELETE /campaigns/{campaign_id}` - Delete campaign

### Posts

- `POST /posts` - Create a new post
- `GET /posts?campaign_id={uuid}` - Get posts (optionally filtered by campaign)
- `PUT /posts/{post_id}` - Update post
- `DELETE /posts/{post_id}` - Delete post

### Expenses

- `POST /expenses` - Add a new expense
- `GET /expenses?campaign_id={uuid}` - Get expenses (optionally filtered by campaign)
- `DELETE /expenses/{expense_id}` - Delete expense

### Dashboard

- `GET /dashboard/summary` - Get dashboard summary statistics
- `GET /dashboard/campaign-spend` - Get campaign spend chart data

## Example Requests

### Create Campaign

```bash
curl -X POST "http://localhost:8000/campaigns" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Diwali Sale 2026",
    "platform": "Instagram",
    "objective": "Sales",
    "budget": 50000,
    "status": "planned",
    "start_date": "2026-10-01",
    "end_date": "2026-10-15"
  }'
```

### Create Post

```bash
curl -X POST "http://localhost:8000/posts" \
  -H "Content-Type: application/json" \
  -d '{
    "campaign_id": "c1a2b3d4-1111-2222-3333-444455556666",
    "title": "Diwali Offer Banner",
    "content": "Flat 50% off on all items",
    "status": "scheduled",
    "scheduled_date": "2026-10-02"
  }'
```

### Add Expense

```bash
curl -X POST "http://localhost:8000/expenses" \
  -H "Content-Type: application/json" \
  -d '{
    "campaign_id": "c1a2b3d4-1111-2222-3333-444455556666",
    "expense_type": "ads",
    "amount": 10000,
    "expense_date": "2026-10-03"
  }'
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database connection and queries
│   ├── models.py            # Pydantic models
│   └── routes/
│       ├── __init__.py
│       ├── campaigns.py     # Campaign endpoints
│       ├── posts.py         # Post endpoints
│       ├── expenses.py      # Expense endpoints
│       └── dashboard.py     # Dashboard endpoints
├── migrations/
│   └── init.sql            # Database migration script
├── api/
│   └── index.py           # Vercel serverless function entry point
├── requirements.txt
├── vercel.json            # Vercel configuration
├── .vercelignore          # Vercel ignore file
├── .env                   # Environment variables (not in git)
└── README.md
```

## Deployment to Vercel

This application is configured for deployment on Vercel.

### Prerequisites

1. A Vercel account (sign up at [vercel.com](https://vercel.com))
2. Vercel CLI installed (optional, for CLI deployment):
   ```bash
   npm i -g vercel
   ```

### Deployment Steps

#### Option 1: Deploy via Vercel Dashboard

1. **Push your code to GitHub/GitLab/Bitbucket**

2. **Import your repository in Vercel**:
   - Go to [vercel.com/new](https://vercel.com/new)
   - Import your Git repository
   - Vercel will automatically detect the FastAPI configuration

3. **Set Environment Variables**:
   - In your Vercel project settings, go to "Environment Variables"
   - Add `DATABASE_URL` with your PostgreSQL connection string
   - Make sure to URL encode special characters in the password (e.g., `&` becomes `%26`)

4. **Deploy**:
   - Click "Deploy"
   - Vercel will build and deploy your application

#### Option 2: Deploy via Vercel CLI

1. **Install Vercel CLI** (if not already installed):
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel**:
   ```bash
   vercel login
   ```

3. **Deploy**:
   ```bash
   vercel
   ```

4. **Set Environment Variables**:
   ```bash
   vercel env add DATABASE_URL
   ```
   Enter your database URL when prompted.

5. **Deploy to Production**:
   ```bash
   vercel --prod
   ```

### Vercel Configuration

The project includes:
- `vercel.json` - Vercel configuration file
- `api/index.py` - Serverless function entry point
- `.vercelignore` - Files to exclude from deployment

### Important Notes for Vercel

- **Connection Pooling**: The database connection pool is optimized for serverless environments with reduced max connections
- **Cold Starts**: First request after inactivity may be slower due to cold starts
- **Environment Variables**: Make sure to set `DATABASE_URL` in Vercel dashboard
- **Database Migration**: Run migrations locally or use a separate migration service before deploying

### Post-Deployment

After deployment, your API will be available at:
- Production: `https://your-project.vercel.app`
- Preview: `https://your-project-git-branch.vercel.app`

Access the API documentation at:
- `https://your-project.vercel.app/docs`

## Notes

- The API uses raw SQL queries (no ORM) as requested
- All database operations are async for better performance
- Connection pooling for performance (optimized for serverless)
- Foreign key constraints ensure data integrity
- Cascade delete is enabled for posts and expenses when a campaign is deleted

