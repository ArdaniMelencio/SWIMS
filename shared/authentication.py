from functools import wraps
from enum import Enum
from shared.log_handler import log
import os

def requires(permission):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            print(function.__init__)
            if permission in args[0]:
                return function(*args, **kwargs)
            print(args)
        return wrapper
    return decorator


PERMISSIONS = {
    'INSERT'    : 0,
    'READ'      : 0,
    'UPDATE'    : 0,
    'DELETE'    : 0
}