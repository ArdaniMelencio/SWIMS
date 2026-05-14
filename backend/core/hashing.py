import bcrypt

def compare_password(system_password, input_password) -> bool:
    return bcrypt.checkpw(input_password.encode('utf-8'), system_password.encode('utf-8'))