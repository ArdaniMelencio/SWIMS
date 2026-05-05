import logging, os
from functools import wraps

def setup_logger(name="inventory.logs"):
    
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "\033[33m%(asctime)s\033[0m | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.WARN)
    return logger

LOG = setup_logger()

def set_level(debug_mode: bool = False):
    
    if debug_mode:
        LOG.setLevel(logging.INFO)
    else:
        LOG.setLevel(logging.WARN)

def log(function):
    """decorator function for logging"""
    @wraps(function)
    def wrapper(*args, **kwargs):
        user = kwargs.get("user", "null")
        try: 
            attempt = function(*args, **kwargs)
            LOG.info(f"[{user}] Called function: {function.__name__}")
            return attempt
        except Exception as e:
            LOG.error(f"[{user}] Failed calling: [{function.__name__}] {e}")
    return wrapper