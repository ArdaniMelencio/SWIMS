"""
Session Engine Helper Module
"""
from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.backends               import default_backend
from cryptography.fernet                        import Fernet
from sqlalchemy.exc                             import OperationalError
from shared.log_handler                         import log
from sqlalchemy                                 import create_engine, Engine
from typing                                     import Optional
from psycopg                                    import sql
import json, base64, psycopg


# Global engine
engine : Optional[Engine] = None

@log
def launch_engine(CONFIG_URL, password: bytes, use_memory: bool = False, use_sqlite: bool = False) -> None:
    """
    Launches the SQLAlchemy engine on the CONFIG_URL location, uses memory depending on sys.argv
    
    Arguments:
     - CONFIG_URL = standard URL for database configuration
     - use_memory = runtime check to decide whether to use sqlite or postgresql
    """
    
    global engine
    
    # Run SQLite in Memory
    if use_memory:
        DB_URL = "sqlite+pysqlite:///:memory:"
        engine = create_engine(DB_URL)
        
    # Run SQLite in Local Storage    
    elif use_sqlite:
        DB_URL = "sqlite+pysqlite:///./test.db"
        engine = create_engine(DB_URL)
        
    # Run PostgreSQL 
    else:
        
        with open(CONFIG_URL, 'r') as file: data = json.loads(file.read())

        key_derived_function = PBKDF2HMAC (
            algorithm=hashes.SHA256(),
            length=32,
            salt=data["salt"].encode('utf-8'),
            iterations=100_000,
            backend=default_backend()
            )
        fernet = Fernet(base64.urlsafe_b64encode(key_derived_function.derive(password)))
        DB_URL = f"postgresql+psycopg://{data['username']}:{fernet.decrypt(data['db_pw']).decode('utf-8')}@localhost/swims"
        
        engine = create_engine(
            DB_URL,
            pool_size=25,
            max_overflow=10,
            pool_pre_ping=True,
            future=True,
            )

    
@log
def get_engine() -> Engine:
    """
    Getter function for SQLAlchemy Engine
    
    Returns:
     - engine: Optional[Engine]"""
     
    if engine == None:
        raise RuntimeError("Database engine is not initialized. Call `launch_engine()` first.")
    return engine
    return engine
    """
    Creates a PostgreSQL user, database, and grants privileges.
    Requires superuser access (e.g., 'postgres' user).
    """
        #--Create user--#
        #--Create Database--#        
        #--Add User Privileges--#
        #--Push Edit to Postgresql--#
    """
    Checks whether the user in `user_input["username"]` exists in the postgresql database
    
    Returns boolean from cur.fetchone()
    """
