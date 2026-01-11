# Social Media Campaign Management API
A production-ready FastAPI backend for managing social media campaigns, posts, and expenses with PostgreSQL (Supabase).
Designed to demonstrate clean REST APIs, real database integration, analytics endpoints, and cloud deployment readiness.


# Overview
This service provides a backend API to manage end-to-end lifecycle of social media campaigns, including:
 . Campaign planning and tracking
 . Campaign posts management
 . Expense tracking per campaign
 . Aggregated analytics for dashboards


The project is structured to reflect real-world backend development practices, including environment-based configuration, database migrations, and cloud deployment compatibility.

# Core Features

# Campaign Management
. Create, update, retrieve, and delete campaigns
. Campaign metadata: platform, objective, budget, timeline, status

# Post Management
. Create and manage posts under campaigns
. Schedule posts and track post status
. Automatic cleanup on campaign deletion

# Expense Tracking
. Track campaign-level expenses
. Categorized expenses with date-based tracking
. Campaign spend calculation

# Dashboard & Analytics
. Summary statistics (campaign count, spend, posts)
. Campaign-wise spend aggregation for charts
. Optimized read-only analytics endpoints

# Tech Stack

. FastAPI — REST API framework
. PostgreSQL — Relational database (Supabase)
. psycopg2 — PostgreSQL driver
. Pydantic — Request/response validation
. Uvicorn — ASGI server
. Vercel — Serverless deployment

# Project Structure

   
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database connection and query helpers
│   ├── models.py            # Pydantic request/response models
│   └── routes/
│       ├── campaigns.py     # Campaign APIs
│       ├── posts.py         # Post APIs
│       ├── expenses.py      # Expense APIs
│       └── dashboard.py     # Analytics APIs
├── migrations/
│   └── init.sql             # Idempotent DB migration script
├── api/
│   └── index.py             # Vercel serverless entry point
├── requirements.txt
├── vercel.json
├── .vercelignore
├── .env.example
└── README.md

# Environment Setup
# Prerequisites

 . Python 3.9+
 . PostgreSQL database (Supabase recommended)
 . Virtual environment enabled

# Installation
# 1. Clone Repository
      git clone <repository-url>
      cd <repository-name>

# 2. Create Virtual Environment
      python3 -m venv env
      source env/bin/activate
# 3. Install Dependencies
      pip install -r requirements.txt

# Environment Variables

   . Create a .env file in the project root:
   . DATABASE_URL=postgresql://postgres:<password>@<host>:5432/postgres

# Database Migration
   . Create required tables using the provided migration script:
      python migrate.py


# Running the Application Locally
   . uvicorn app.main:app --reload

# API Documentation
   Interactive documentation is automatically generated:
# Swagger UI:
   http://localhost:8000/docs
# ReDoc:
   http://localhost:8000/redoc


# API Endpoints Summary

# Campaigns
 . POST /campaigns
 . GET /campaigns
 . GET /campaigns/{campaign_id}
 . PUT /campaigns/{campaign_id}
 . DELETE /campaigns/{campaign_id}

# Posts
 . POST /posts
 . GET /posts
 . PUT /posts/{post_id}
 . DELETE /posts/{post_id}

# Expenses
 . POST /expenses
 . GET /expenses
 . DELETE /expenses/{expense_id}

# Dashboard
 . GET /dashboard/summary
 . GET /dashboard/campaign-spend


# Deployment (Vercel)
 . The project is configured for Vercel serverless deployment.

# Deployment Steps
    Push code to a public Git repository
    Import the repository into Vercel
    Set environment variables in Vercel dashboard:
      DATABASE_URL
   Deploy

# After deployment:
      https://<project-name>.vercel.app


# API docs available at:
      https://<project-name>.vercel.app/docs


# Production Considerations
   Optimized database connections for serverless environments
   Connection pooling limits configured for Supabase
   Safe cascading deletes via foreign key constraints
   Stateless API design

# How to Test (Quick)
   Create a campaign
   Add posts and expenses to the campaign
   Fetch dashboard summary
   Verify campaign spend aggregation
   Delete campaign and confirm cascade cleanup

# Purpose of This Project
   This project was built as part of a technical evaluation to demonstrate:
      . Backend API design
      . Database modeling
      . Analytics endpoints
      . Cloud deployment readiness
      . Clean, maintainable code structure
