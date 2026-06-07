from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from backend.db.engine import get_engine

def get_session_factory() -> async_sessionmaker:
    """Creates new async session"""
    SessionLocal = async_sessionmaker(bind=get_engine(), class_=AsyncSession, expire_on_commit=False)
    return SessionLocal

@asynccontextmanager
async def get_session():
    """
    Asynchronous context manager for session management
    
    Examples
    --------
    with get_session() as session:
        #--logic here--#
    """
    session : AsyncSession = get_session_factory()()
    try:
        await session.begin()
        yield session
        await session.flush()
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()
        
async def as_session():
    """FastAPI asynchronous session Depends"""
    session = get_session_factory()()
    try:
        await session.begin()
        yield session
        await session.flush()
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()