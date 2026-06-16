import bcrypt

def compare_password(system_password, input_password) -> bool:
    """Compares password to system-stored info, returns bcrypt.checkpw result"""
    return bcrypt.checkpw(input_password.encode('utf-8'), system_password.encode('utf-8'))

def get_hashed(entry : str) -> str:
    """Hashes entry argument, returns a bcrypt.hashpw decoded to utf-8"""
    return bcrypt.hashpw(entry.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')