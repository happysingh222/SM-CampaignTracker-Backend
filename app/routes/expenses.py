from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID

from app.models import ExpenseCreate, ExpenseResponse, MessageResponse
from app.database import (
    execute_query,
    execute_one,
    execute_insert,
    execute_update
)

router = APIRouter(
    prefix="/expenses",
    tags=["expenses"]
)

# =========================================================
# CREATE EXPENSE
# =========================================================

@router.post("", response_model=ExpenseResponse, status_code=201)
async def create_expense(expense: ExpenseCreate):
    """Add a new expense"""

    # Check if campaign exists
    campaign_check = await execute_one(
        "SELECT id FROM campaigns WHERE id = %s",
        str(expense.campaign_id)
    )
    if not campaign_check:
        raise HTTPException(status_code=404, detail="Campaign not found")

    query = """
        INSERT INTO expenses (
            campaign_id,
            expense_type,
            amount,
            expense_date
        )
        VALUES (%s, %s, %s, %s)
        RETURNING
            id,
            campaign_id,
            expense_type,
            amount,
            expense_date,
            created_at
    """
    try:
        row = await execute_insert(
            query,
            str(expense.campaign_id),
            expense.expense_type,
            expense.amount,
            expense.expense_date
        )
        return ExpenseResponse(**dict(row))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# =========================================================
# GET EXPENSES (OPTIONAL FILTER BY CAMPAIGN)
# =========================================================

@router.get("", response_model=List[ExpenseResponse])
async def get_expenses(
    campaign_id: Optional[UUID] = Query(None)
):
    """Get expenses, optionally filtered by campaign_id"""

    if campaign_id:
        query = """
            SELECT
                id,
                campaign_id,
                expense_type,
                amount,
                expense_date,
                created_at
            FROM expenses
            WHERE campaign_id = %s
            ORDER BY expense_date DESC
        """
        try:
            rows = await execute_query(query, str(campaign_id))
            return [ExpenseResponse(**dict(row)) for row in rows]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    query = """
        SELECT
            id,
            campaign_id,
            expense_type,
            amount,
            expense_date,
            created_at
        FROM expenses
        ORDER BY expense_date DESC
    """
    try:
        rows = await execute_query(query)
        return [ExpenseResponse(**dict(row)) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# DELETE EXPENSE
# =========================================================

@router.delete("/{expense_id}", response_model=MessageResponse)
async def delete_expense(expense_id: UUID):
    """Delete an expense"""

    query = "DELETE FROM expenses WHERE id = %s"
    try:
        result = await execute_update(query, str(expense_id))
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Expense not found")
        return MessageResponse(message="Expense deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
