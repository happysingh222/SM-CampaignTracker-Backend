from fastapi import APIRouter, HTTPException
from typing import List
from uuid import UUID

from app.models import (
    CampaignCreate,
    CampaignUpdate,
    CampaignResponse,
    CampaignSummary,
    MessageResponse
)
from app.database import (
    execute_query,
    execute_one,
    execute_insert,
    execute_update
)

router = APIRouter(
    prefix="/campaigns",
    tags=["campaigns"]
)

# =========================================================
# CREATE CAMPAIGN
# =========================================================

@router.post("", response_model=CampaignResponse, status_code=201)
async def create_campaign(campaign: CampaignCreate):
    query = """
        INSERT INTO campaigns (
            name,
            platform,
            objective,
            budget,
            status,
            start_date,
            end_date
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING
            id,
            name,
            platform,
            objective,
            budget,
            status,
            start_date,
            end_date,
            created_at,
            updated_at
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


# =========================================================
# GET ALL CAMPAIGNS
# =========================================================

@router.get("", response_model=List[CampaignSummary])
async def get_all_campaigns():
    query = """
        SELECT
            id,
            name,
            platform,
            status,
            budget
        FROM campaigns
        ORDER BY created_at DESC
    """
    try:
        rows = await execute_query(query)
        return [CampaignSummary(**dict(row)) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# GET CAMPAIGN BY ID
# =========================================================

@router.get("/{campaign_id}", response_model=CampaignResponse)
async def get_campaign_by_id(campaign_id: UUID):
    query = """
        SELECT
            id,
            name,
            platform,
            objective,
            budget,
            status,
            start_date,
            end_date,
            created_at,
            updated_at
        FROM campaigns
        WHERE id = %s
    """
    try:
        row = await execute_one(query, str(campaign_id))  # ✅ FIX
        if not row:
            raise HTTPException(status_code=404, detail="Campaign not found")
        return CampaignResponse(**dict(row))
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# UPDATE CAMPAIGN
# =========================================================

@router.put("/{campaign_id}", response_model=MessageResponse)
async def update_campaign(campaign_id: UUID, campaign: CampaignUpdate):
    updates = []
    values = []

    if campaign.name is not None:
        updates.append("name = %s")
        values.append(campaign.name)

    if campaign.platform is not None:
        updates.append("platform = %s")
        values.append(campaign.platform)

    if campaign.objective is not None:
        updates.append("objective = %s")
        values.append(campaign.objective)

    if campaign.budget is not None:
        updates.append("budget = %s")
        values.append(campaign.budget)

    if campaign.status is not None:
        updates.append("status = %s")
        values.append(campaign.status)

    if campaign.start_date is not None:
        updates.append("start_date = %s")
        values.append(campaign.start_date)

    if campaign.end_date is not None:
        updates.append("end_date = %s")
        values.append(campaign.end_date)

    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    updates.append("updated_at = CURRENT_TIMESTAMP")

    query = f"""
        UPDATE campaigns
        SET {', '.join(updates)}
        WHERE id = %s
    """

    values.append(str(campaign_id))  # ✅ FIX

    try:
        result = await execute_update(query, *values)
        if result == "UPDATE 0":
            raise HTTPException(status_code=404, detail="Campaign not found")
        return MessageResponse(message="Campaign updated successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# DELETE CAMPAIGN 
# =========================================================

@router.delete("/{campaign_id}", response_model=MessageResponse)
async def delete_campaign(campaign_id: UUID):
    query = "DELETE FROM campaigns WHERE id = %s"
    try:
        result = await execute_update(query, str(campaign_id))  # ✅ FIX
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Campaign not found")
        return MessageResponse(message="Campaign deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
