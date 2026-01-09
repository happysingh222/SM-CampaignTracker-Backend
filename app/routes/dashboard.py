from fastapi import APIRouter, HTTPException
from typing import List

from app.models import DashboardSummary, CampaignSpend
from app.database import execute_query, execute_one

router = APIRouter(
    prefix="/dashboard",
    tags=["dashboard"]
)

# =========================================================
# DASHBOARD SUMMARY
# =========================================================

@router.get("/summary", response_model=DashboardSummary)
async def get_dashboard_summary():
    """Get dashboard summary statistics"""
    try:
        total_campaigns_row = await execute_one(
            "SELECT COUNT(*) AS count FROM campaigns"
        )
        active_campaigns_row = await execute_one(
            "SELECT COUNT(*) AS count FROM campaigns WHERE status = 'active'"
        )
        completed_campaigns_row = await execute_one(
            "SELECT COUNT(*) AS count FROM campaigns WHERE status = 'completed'"
        )
        total_budget_row = await execute_one(
            "SELECT COALESCE(SUM(budget), 0) AS total FROM campaigns"
        )
        total_spent_row = await execute_one(
            "SELECT COALESCE(SUM(amount), 0) AS total FROM expenses"
        )

        total_campaigns = total_campaigns_row.get("count", 0)
        active_campaigns = active_campaigns_row.get("count", 0)
        completed_campaigns = completed_campaigns_row.get("count", 0)
        total_budget = float(total_budget_row.get("total", 0))
        total_spent = float(total_spent_row.get("total", 0))
        remaining_budget = total_budget - total_spent

        return DashboardSummary(
            total_campaigns=total_campaigns,
            active_campaigns=active_campaigns,
            completed_campaigns=completed_campaigns,
            total_budget=total_budget,
            total_spent=total_spent,
            remaining_budget=remaining_budget
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# CAMPAIGN SPEND CHART
# =========================================================

@router.get("/campaign-spend", response_model=List[CampaignSpend])
async def get_campaign_spend():
    """Get campaign-wise spend data"""
    query = """
        SELECT
            c.name AS campaign_name,
            COALESCE(SUM(e.amount), 0) AS total_spent
        FROM campaigns c
        LEFT JOIN expenses e ON c.id = e.campaign_id
        GROUP BY c.id, c.name
        ORDER BY total_spent DESC
    """
    try:
        rows = await execute_query(query)
        return [
            CampaignSpend(
                campaign_name=row["campaign_name"],
                total_spent=float(row["total_spent"] or 0)
            )
            for row in rows
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
