import os
import psycopg2
from psycopg2 import pool
from psycopg2.extras import RealDictCursor
from typing import Optional, List, Dict, Any
from dotenv import load_dotenv
import asyncio
from concurrent.futures import ThreadPoolExecutor

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Connection pool
_pool: Optional[pool.ThreadedConnectionPool] = None
_executor = ThreadPoolExecutor(max_workers=10)


def get_db_pool() -> pool.ThreadedConnectionPool:
    """Get or create database connection pool"""
    global _pool
    if _pool is None or _pool.closed:
        try:
            # psycopg2 accepts postgresql:// connection strings directly
            _pool = pool.ThreadedConnectionPool(
                minconn=1,
                maxconn=5,  # Reduced for serverless environments
                dsn=DATABASE_URL,
                cursor_factory=RealDictCursor
            )
        except Exception as e:
            # If pool creation fails, reset and try again
            _pool = None
            raise e
    return _pool


def close_db_pool():
    """Close database connection pool"""
    global _pool
    if _pool:
        _pool.closeall()
        _pool = None


def _execute_query_sync(query: str, *args) -> List[Dict[str, Any]]:
    """Synchronous query execution"""
    pool = get_db_pool()
    conn = pool.getconn()
    try:
        with conn.cursor() as cur:
            cur.execute(query, args)
            return cur.fetchall()
    finally:
        pool.putconn(conn)


def _execute_one_sync(query: str, *args) -> Optional[Dict[str, Any]]:
    """Synchronous query execution returning one row"""
    pool = get_db_pool()
    conn = pool.getconn()
    try:
        with conn.cursor() as cur:
            cur.execute(query, args)
            return cur.fetchone()
    finally:
        pool.putconn(conn)


def _execute_insert_sync(query: str, *args) -> Optional[Dict[str, Any]]:
    """Synchronous insert execution"""
    pool = get_db_pool()
    conn = pool.getconn()
    try:
        with conn.cursor() as cur:
            cur.execute(query, args)
            conn.commit()
            return cur.fetchone()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        pool.putconn(conn)


def _execute_update_sync(query: str, *args) -> str:
    """Synchronous update/delete execution"""
    pool = get_db_pool()
    conn = pool.getconn()
    try:
        with conn.cursor() as cur:
            cur.execute(query, args)
            conn.commit()
            return cur.statusmessage
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        pool.putconn(conn)


async def execute_query(query: str, *args) -> List[Dict[str, Any]]:
    """Execute a query and return results (async wrapper)"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(_executor, _execute_query_sync, query, *args)


async def execute_one(query: str, *args) -> Optional[Dict[str, Any]]:
    """Execute a query and return one row (async wrapper)"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(_executor, _execute_one_sync, query, *args)


async def execute_insert(query: str, *args) -> Optional[Dict[str, Any]]:
    """Execute an insert query and return the inserted row (async wrapper)"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(_executor, _execute_insert_sync, query, *args)


async def execute_update(query: str, *args) -> str:
    """Execute an update/delete query (async wrapper)"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(_executor, _execute_update_sync, query, *args)

