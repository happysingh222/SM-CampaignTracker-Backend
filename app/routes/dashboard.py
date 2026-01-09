from fastapi import APIRouter, HTTPException
from typing import List
from app.models import DashboardSummary, CampaignSpend
from app.database import execute_query, execute_one

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=DashboardSummary)
async def get_dashboard_summary():
    """Get dashboard summary statistics"""
    try:
        # Get total campaigns
        total_campaigns_result = await execute_one(
            "SELECT COUNT(*) as count FROM campaigns"
        )
        total_campaigns = total_campaigns_result['count']
        
        # Get active campaigns
        active_campaigns_result = await execute_one(
            "SELECT COUNT(*) as count FROM campaigns WHERE status = 'active'"
        )
        active_campaigns = active_campaigns_result['count']
        
        # Get completed campaigns
        completed_campaigns_result = await execute_one(
            "SELECT COUNT(*) as count FROM campaigns WHERE status = 'completed'"
        )
        completed_campaigns = completed_campaigns_result['count']
        
        # Get total budget
        total_budget_result = await execute_one(
            "SELECT COALESCE(SUM(budget), 0) as total FROM campaigns"
        )
        total_budget = float(total_budget_result['total'] or 0)
        
        # Get total spent
        total_spent_result = await execute_one(
            "SELECT COALESCE(SUM(amount), 0) as total FROM expenses"
        )
        total_spent = float(total_spent_result['total'] or 0)
        
        # Calculate remaining budget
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


@router.get("/campaign-spend", response_model=List[CampaignSpend])
async def get_campaign_spend():
    """Get campaign spend chart data"""
    query = """
        SELECT 
            c.name as campaign_name,
            COALESCE(SUM(e.amount), 0) as total_spent
        FROM campaigns c
        LEFT JOIN expenses e ON c.id = e.campaign_id
        GROUP BY c.id, c.name
        ORDER BY total_spent DESC
    """
    try:
        results = await execute_query(query)
        return [
            CampaignSpend(
                campaign_name=row['campaign_name'],
                total_spent=float(row['total_spent'] or 0)
            )
            for row in results
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

