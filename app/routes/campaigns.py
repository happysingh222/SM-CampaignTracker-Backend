from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID
from app.models import (
    CampaignCreate, CampaignUpdate, CampaignResponse, 
    CampaignSummary, MessageResponse
)
from app.database import execute_query, execute_one, execute_insert, execute_update

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


@router.post("", response_model=CampaignResponse, status_code=201)
async def create_campaign(campaign: CampaignCreate):
    """Create a new campaign"""
    query = """
        INSERT INTO campaigns (name, platform, objective, budget, status, start_date, end_date)
        VALUES ($1, $2, $3, $4, $5, $6, $7)
        RETURNING id, name, platform, objective, budget, status, start_date, end_date, created_at, updated_at
    """
    try:
        result = await execute_insert(
            query,
            campaign.name,
            campaign.platform,
            campaign.objective,
            campaign.budget,
            campaign.status,
            campaign.start_date,
            campaign.end_date
        )
        
        return CampaignResponse(**dict(result))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=List[CampaignSummary])
async def get_all_campaigns():
    """Get all campaigns"""
    query = """
        SELECT id, name, platform, status, budget
        FROM campaigns
        ORDER BY created_at DESC
    """
    try:
        results = await execute_query(query)
        return [CampaignSummary(**dict(row)) for row in results]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{campaign_id}", response_model=CampaignResponse)
async def get_campaign_by_id(campaign_id: UUID):
    """Get campaign by ID"""
    query = """
        SELECT id, name, platform, objective, budget, status, start_date, end_date, created_at, updated_at
        FROM campaigns
        WHERE id = $1
    """
    try:
        result = await execute_one(query, campaign_id)
        if not result:
            raise HTTPException(status_code=404, detail="Campaign not found")
        return CampaignResponse(**dict(result))
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{campaign_id}", response_model=MessageResponse)
async def update_campaign(campaign_id: UUID, campaign: CampaignUpdate):
    """Update a campaign"""
    # Build dynamic update query
    updates = []
    values = []
    param_count = 1
    
    if campaign.name is not None:
        updates.append(f"name = ${param_count}")
        values.append(campaign.name)
        param_count += 1
    if campaign.platform is not None:
        updates.append(f"platform = ${param_count}")
        values.append(campaign.platform)
        param_count += 1
    if campaign.objective is not None:
        updates.append(f"objective = ${param_count}")
        values.append(campaign.objective)
        param_count += 1
    if campaign.budget is not None:
        updates.append(f"budget = ${param_count}")
        values.append(campaign.budget)
        param_count += 1
    if campaign.status is not None:
        updates.append(f"status = ${param_count}")
        values.append(campaign.status)
        param_count += 1
    if campaign.start_date is not None:
        updates.append(f"start_date = ${param_count}")
        values.append(campaign.start_date)
        param_count += 1
    if campaign.end_date is not None:
        updates.append(f"end_date = ${param_count}")
        values.append(campaign.end_date)
        param_count += 1
    
    if not updates:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    updates.append(f"updated_at = CURRENT_TIMESTAMP")
    values.append(campaign_id)
    
    query = f"""
        UPDATE campaigns
        SET {', '.join(updates)}
        WHERE id = ${param_count}
    """
    
    try:
        result = await execute_update(query, *values)
        if result == "UPDATE 0":
            raise HTTPException(status_code=404, detail="Campaign not found")
        return MessageResponse(message="Campaign updated successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{campaign_id}", response_model=MessageResponse)
async def delete_campaign(campaign_id: UUID):
    """Delete a campaign"""
    query = "DELETE FROM campaigns WHERE id = $1"
    try:
        result = await execute_update(query, campaign_id)
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Campaign not found")
        return MessageResponse(message="Campaign deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

