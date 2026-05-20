from logging import getLogger, info, error, DEBUG, INFO, WARNING, ERROR, CRITICAL, Formatter, StreamHandler, Filter, LogRecord
import os
from uvicorn.logging import ColourizedFormatter
from functools import wraps



def setup_logger(name : str ="uvicorn.error"):
    
    logger = getLogger(name)
    
    if not logger.handlers:
        handler = StreamHandler()
        formatter = ColourizedFormatter(
            fmt= "%(asctime)s - %(levelprefix)s %(message)s",
            datefmt= "%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(INFO)
        
    return logger


LOG = setup_logger()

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

LOG_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "()": "uvicorn.logging.DefaultFormatter",
            "fmt": "%(asctime)s - %(levelprefix)s %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
        "access": {
            "()": "uvicorn.logging.AccessFormatter",
            "fmt": '%(asctime)s - %(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s',
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
        
    },
    "handlers": {
        "default": {
            "formatter": "default",
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stderr",
        },
        "access": {
            "formatter": "access",
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stdout",
        },
    },
    "loggers": {
        "uvicorn": {"level": "DEBUG", "propagate": False},
        "uvicorn.error": {"handlers":["default"], "level": "DEBUG"},
        "uvicorn.access": {"handlers": ["access"], "level": "DEBUG", "propagate": False},
    }
}