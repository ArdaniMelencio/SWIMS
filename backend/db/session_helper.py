from shared.log_handler import log
from backend.db.engine import get_engine
from sqlalchemy.orm import Session
from contextlib import contextmanager

# GLOBAL VARIABLES
session : Session 

@log
def start_session():
    global session
    session = Session(bind=get_engine())

@log
@contextmanager
def get_session():
    
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()