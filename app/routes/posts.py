from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID
from app.models import PostCreate, PostUpdate, PostResponse, MessageResponse
from app.database import execute_query, execute_one, execute_insert, execute_update

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("", response_model=PostResponse, status_code=201)
async def create_post(post: PostCreate):
    """Create a new post"""
    # Verify campaign exists
    campaign_check = await execute_one(
        "SELECT id FROM campaigns WHERE id = $1",
        post.campaign_id
    )
    if not campaign_check:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    query = """
        INSERT INTO posts (campaign_id, title, content, status, scheduled_date)
        VALUES ($1, $2, $3, $4, $5)
        RETURNING id, campaign_id, title, content, status, scheduled_date, likes, comments, shares, created_at
    """
    try:
        result = await execute_insert(
            query,
            post.campaign_id,
            post.title,
            post.content,
            post.status,
            post.scheduled_date
        )
        return PostResponse(**dict(result))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=List[PostResponse])
async def get_posts(campaign_id: Optional[UUID] = Query(None)):
    """Get posts, optionally filtered by campaign_id"""
    if campaign_id:
        query = """
            SELECT id, campaign_id, title, content, status, scheduled_date, likes, comments, shares, created_at
            FROM posts
            WHERE campaign_id = $1
            ORDER BY created_at DESC
        """
        try:
            results = await execute_query(query, campaign_id)
            return [PostResponse(**dict(row)) for row in results]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    else:
        query = """
            SELECT id, campaign_id, title, content, status, scheduled_date, likes, comments, shares, created_at
            FROM posts
            ORDER BY created_at DESC
        """
        try:
            results = await execute_query(query)
            return [PostResponse(**dict(row)) for row in results]
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


@router.put("/{post_id}", response_model=MessageResponse)
async def update_post(post_id: UUID, post: PostUpdate):
    """Update a post"""
    # Build dynamic update query
    updates = []
    values = []
    param_count = 1
    
    if post.title is not None:
        updates.append(f"title = ${param_count}")
        values.append(post.title)
        param_count += 1
    if post.content is not None:
        updates.append(f"content = ${param_count}")
        values.append(post.content)
        param_count += 1
    if post.status is not None:
        updates.append(f"status = ${param_count}")
        values.append(post.status)
        param_count += 1
    if post.scheduled_date is not None:
        updates.append(f"scheduled_date = ${param_count}")
        values.append(post.scheduled_date)
        param_count += 1
    if post.likes is not None:
        updates.append(f"likes = ${param_count}")
        values.append(post.likes)
        param_count += 1
    if post.comments is not None:
        updates.append(f"comments = ${param_count}")
        values.append(post.comments)
        param_count += 1
    if post.shares is not None:
        updates.append(f"shares = ${param_count}")
        values.append(post.shares)
        param_count += 1
    
    if not updates:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    values.append(post_id)
    
    query = f"""
        UPDATE posts
        SET {', '.join(updates)}
        WHERE id = ${param_count}
    """
    
    try:
        result = await execute_update(query, *values)
        if result == "UPDATE 0":
            raise HTTPException(status_code=404, detail="Post not found")
        return MessageResponse(message="Post updated successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{post_id}", response_model=MessageResponse)
async def delete_post(post_id: UUID):
    """Delete a post"""
    query = "DELETE FROM posts WHERE id = $1"
    try:
        result = await execute_update(query, post_id)
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Post not found")
        return MessageResponse(message="Post deleted successfully")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

