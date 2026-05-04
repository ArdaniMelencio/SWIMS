# Create database using login auth
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from cryptography.fernet import Fernet
import bcrypt, json

def launch_engine(CONFIG_URL):
    
    with open(CONFIG_URL, 'r') as file:
        data = json.loads(file.read())
    
    fernet = Fernet(data['db_key'])
    DB_URL = f"postgresql+psycopg://{data['username']}:{fernet.decrypt(data['db_pw'])}@localhost/SWIMS_DB"
    
    return create_engine(DB_URL)