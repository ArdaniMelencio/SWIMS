"""
Session Engine Helper Module
"""
import psycopg
import base64
import json

from typing                                     import Optional

from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.backends               import default_backend
from cryptography.fernet                        import Fernet
from sqlalchemy.ext.asyncio                     import AsyncEngine, create_async_engine
from sqlalchemy.exc                             import OperationalError
from psycopg                                    import sql

from shared.log_handler                         import LOG, setup_logger


# Global engine
engine : Optional[AsyncEngine] = None

def launch_engine(CONFIG_URL, password: bytes, database_mode : int = 0) -> None:
    """
    Launches the SQLAlchemy engine on the CONFIG_URL location, uses memory depending on sys.argv
    
    Parameters
    ----------
     - CONFIG_URL = standard URL for database configuration
     - use_memory = runtime check to decide whether to use sqlite or postgresql
    """
    
    global engine
    DB_URL : str = ""
    
    LOG.info(f"Waiting for engine startup.")
    
    if database_mode == 1: # Run in Memory
        DB_URL = "sqlite+aiosqlite:///:memory:"
    elif database_mode == 2: # Run in local SQLite
        DB_URL = "sqlite+aiosqlite:///./SWIMS_sqlite.db"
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
        DB_URL = f"postgresql+asyncpg://{data['username']}:{fernet.decrypt(data['db_pw']).decode('utf-8')}@localhost/swims"
    
    
    if database_mode == 0:
        async_engine = create_async_engine(
            DB_URL,
            pool_size=25,
            max_overflow=10,
            pool_pre_ping=True,
            future=True,
            )
    else:
        async_engine = create_async_engine(DB_URL)
        
    LOG.debug(f"Launching engine as [{async_engine.url}]")
    
    engine = async_engine
    
    LOG.info("Engine startup complete.")
        
        
        
    

def get_engine() -> AsyncEngine:
    """
    Getter function for SQLAlchemy Engine
    
    Returns
    -------
     - engine: Optional[Engine]"""
     
    if engine == None:
        LOG.warning("Database engine is not initialized")
        raise RuntimeError("Database engine is not initialized. Call `launch_engine()` first.")
    return engine


def create_database(user_input: dict, super_pass: str) -> None:
    """
    Creates a PostgreSQL user, database, and grants privileges.
    Requires superuser access (e.g., 'postgres' user).
    """
    
    try: 
        conn = psycopg.connect(
            dbname="postgres", 
            user="postgres", 
            password=super_pass,
            host="localhost",
            port=5432
            )
        conn.autocommit = True
        cur = conn.cursor()
        
        #--Create user--#
        try:
            cur.execute(
                sql.SQL("CREATE USER {} WITH PASSWORD {}").format(
                    sql.Identifier(user_input["username"]),
                    sql.Literal(user_input["password"])
                    ))
            print(f"Created new user {user_input["username"]}")
        except Exception as e:
            print(e)

        #--Create Database--#        
        try:
            cur.execute(sql.SQL("CREATE DATABASE {} OWNER {}").format(
                sql.Identifier("swims"),
                sql.Identifier(user_input["username"])
                    ))
            print(f"Created database swims.")
        except psycopg.errors.DuplicateDatabase:
            print(f"Database swims already exists.")        
        
        #--Add User Privileges--#
        cur.execute(sql.SQL("GRANT ALL PRIVILEGES ON DATABASE {} TO {}").format(
            sql.Identifier("swims"),
            sql.Identifier(user_input["username"])
                ))
        print(f"Granted privileges to `{user_input['username']}`.")

        #--Push Edit to Postgresql--#
        cur.close()
        conn.close()
        
    except OperationalError as e:
        raise RuntimeError(f"Failed to connect to PostgreSQL: {e}")
    
def user_exists(user_input: dict, super_pass: str) -> bool:
    """
    Checks whether the user in `user_input["username"]` exists in the postgresql database
    
    Returns
    -------
     - boolean from cur.fetchone()
    """
    
    LOG.info(f"Looking for user {user_input['username']} in PostgreSQL server")
    conn = psycopg.connect(dbname="postgres", user="postgres", password=super_pass)
    with conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (user_input["username"],))
            if cur.fetchone():
                LOG.info("User exists... returning to default commands")
                return True
            else:
                LOG.warning("User does not exist... executing database creation")
                return False