from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID

from app.models import (
    PostCreate,
    PostUpdate,
    PostResponse,
    MessageResponse
)
from app.database import (
    execute_query,
    execute_one,
    execute_insert,
    execute_update
)

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)

# =========================================================
# CREATE POST
# =========================================================

@router.post("", response_model=PostResponse, status_code=201)
async def create_post(post: PostCreate):
    """Create a new post"""

    # Verify campaign exists
    campaign_check = await execute_one(
        "SELECT id FROM campaigns WHERE id = %s",
        str(post.campaign_id)
    )
    if not campaign_check:
        raise HTTPException(status_code=404, detail="Campaign not found")

    query = """
        INSERT INTO posts (
            campaign_id,
            title,
            content,
            status,
            scheduled_date
        )
        VALUES (%s, %s, %s, %s, %s)
        RETURNING
            id,
            campaign_id,
            title,
            content,
            status,
            scheduled_date,
            likes,
            comments,
            shares,
            created_at
    """
    try:
        row = await execute_insert(
            query,
            str(post.campaign_id),
            post.title,
            post.content,
            post.status,
            post.scheduled_date
        )
        return PostResponse(**dict(row))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# =========================================================
# GET POSTS (OPTIONAL FILTER BY CAMPAIGN)
# =========================================================

@router.get("", response_model=List[PostResponse])
async def get_posts(
    campaign_id: Optional[UUID] = Query(None)
):
    """Get posts, optionally filtered by campaign_id"""

    if campaign_id:
        query = """
            SELECT
                id,
                campaign_id,
                title,
                content,
                status,
                scheduled_date,
                likes,
                comments,
                shares,
                created_at
            FROM posts
            WHERE campaign_id = %s
            ORDER BY created_at DESC
        """
        try:
            rows = await execute_query(query, str(campaign_id))
            return [PostResponse(**dict(row)) for row in rows]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    query = """
        SELECT
            id,
            campaign_id,
            title,
            content,
            status,
            scheduled_date,
            likes,
            comments,
            shares,
            created_at
        FROM posts
        ORDER BY created_at DESC
    """
    try:
        rows = await execute_query(query)
        return [PostResponse(**dict(row)) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# UPDATE POST
# =========================================================

@router.put("/{post_id}", response_model=MessageResponse)
async def update_post(post_id: UUID, post: PostUpdate):
    """Update a post"""

    updates = []
    values = []

    if post.title is not None:
        updates.append("title = %s")
        values.append(post.title)

    if post.content is not None:
        updates.append("content = %s")
        values.append(post.content)

    if post.status is not None:
        updates.append("status = %s")
        values.append(post.status)

    if post.scheduled_date is not None:
        updates.append("scheduled_date = %s")
        values.append(post.scheduled_date)

    if post.likes is not None:
        updates.append("likes = %s")
        values.append(post.likes)

    if post.comments is not None:
        updates.append("comments = %s")
        values.append(post.comments)

    if post.shares is not None:
        updates.append("shares = %s")
        values.append(post.shares)

    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    query = f"""
        UPDATE posts
        SET {', '.join(updates)}
        WHERE id = %s
    """

    values.append(str(post_id))

    try:
        result = await execute_update(query, *values)
        if result == "UPDATE 0":
            raise HTTPException(status_code=404, detail="Post not found")
        return MessageResponse(message="Post updated successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================
# DELETE POST
# =========================================================

@router.delete("/{post_id}", response_model=MessageResponse)
async def delete_post(post_id: UUID):
    """Delete a post"""

    query = "DELETE FROM posts WHERE id = %s"
    try:
        result = await execute_update(query, str(post_id))
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Post not found")
        return MessageResponse(message="Post deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
