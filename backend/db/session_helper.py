from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from shared.log_handler import log
from backend.db.engine import get_engine
from sqlalchemy.orm import Session, sessionmaker
from contextlib import asynccontextmanager, contextmanager

# GLOBAL VARIABLES
# One session factory (module-level)
SessionLocal: async_sessionmaker 

def start_session():

    global SessionLocal
    SessionLocal = async_sessionmaker(bind=get_engine(), class_=AsyncSession, expire_on_commit=False)

def get_session_factory() -> async_sessionmaker:
    print(get_engine())
    SessionLocal = async_sessionmaker(bind=get_engine(), class_=AsyncSession, expire_on_commit=False)
    return SessionLocal

@asynccontextmanager
async def get_session():
    session : AsyncSession = get_session_factory()()
    try:
        await session.begin()
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        session.close()
        
async def as_session():
    session = SessionLocal()
    try:
        await session.begin()
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()