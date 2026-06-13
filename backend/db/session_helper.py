from shared.log_handler import log
from backend.db.engine import get_engine
from sqlalchemy.orm import Session, sessionmaker
from contextlib import contextmanager

# GLOBAL VARIABLES
# One session factory (module-level)
SessionLocal: sessionmaker 

def start_session():

    global SessionLocal
    SessionLocal = sessionmaker(bind=get_engine())

def get_session_factory() -> sessionmaker:
    
    SessionLocal = sessionmaker(bind=get_engine())
    return SessionLocal

@contextmanager
def get_session():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()