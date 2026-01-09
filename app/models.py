from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime
from uuid import UUID


# Campaign Models
class CampaignCreate(BaseModel):
    name: str = Field(..., max_length=255)
    platform: str = Field(..., max_length=50)
    objective: Optional[str] = Field(None, max_length=50)
    budget: float = Field(..., ge=0)
    status: str = Field(default="planned", max_length=20)
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class CampaignUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    platform: Optional[str] = Field(None, max_length=50)
    objective: Optional[str] = Field(None, max_length=50)
    budget: Optional[float] = Field(None, ge=0)
    status: Optional[str] = Field(None, max_length=20)
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class CampaignResponse(BaseModel):
    id: UUID
    name: str
    platform: str
    objective: Optional[str]
    budget: float
    status: str
    start_date: Optional[date]
    end_date: Optional[date]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CampaignSummary(BaseModel):
    id: UUID
    name: str
    platform: str
    status: str
    budget: float


# Post Models
class PostCreate(BaseModel):
    campaign_id: UUID
    title: str = Field(..., max_length=255)
    content: Optional[str] = None
    status: str = Field(default="draft", max_length=20)
    scheduled_date: Optional[date] = None


class PostUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    content: Optional[str] = None
    status: Optional[str] = Field(None, max_length=20)
    scheduled_date: Optional[date] = None
    likes: Optional[int] = Field(None, ge=0)
    comments: Optional[int] = Field(None, ge=0)
    shares: Optional[int] = Field(None, ge=0)


class PostResponse(BaseModel):
    id: UUID
    campaign_id: UUID
    title: str
    content: Optional[str]
    status: str
    scheduled_date: Optional[date]
    likes: int
    comments: int
    shares: int
    created_at: datetime

    class Config:
        from_attributes = True


# Expense Models
class ExpenseCreate(BaseModel):
    campaign_id: UUID
    expense_type: str = Field(..., max_length=50)
    amount: float = Field(..., ge=0)
    expense_date: date


class ExpenseResponse(BaseModel):
    id: UUID
    campaign_id: UUID
    expense_type: str
    amount: float
    expense_date: date
    created_at: datetime

    class Config:
        from_attributes = True


# Dashboard Models
class DashboardSummary(BaseModel):
    total_campaigns: int
    active_campaigns: int
    completed_campaigns: int
    total_budget: float
    total_spent: float
    remaining_budget: float


class CampaignSpend(BaseModel):
    campaign_name: str
    total_spent: float


# Response Models
class MessageResponse(BaseModel):
    message: str

