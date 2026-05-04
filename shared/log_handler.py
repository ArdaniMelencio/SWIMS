import logging, os
from functools import wraps

def setup_logger(name="inventory.logs"):
    
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.WARN)
    return logger

LOG = setup_logger()

def log(function):
    """decorator function for logging"""
    @wraps(function)
    def wrapper(*args, **kwargs):
        user = kwargs.get("user", "null")
        LOG.info(f"[{user}] Calling function: {function.__name__}({args[1:] if args else ''}, {kwargs})")
        
        try: 
            attempt = function(*args, **kwargs)
            LOG.info(f"[{user}] Called function: {function.__name__}")
            return attempt
        except Exception as e:
            LOG.error(f"[{user}] Failed calling: [{function.__name__}] {e}")
    return wrapper