from passlib.context import CryptContext  # paswsword hashing

pwd_context = CryptContext(schemes=["bcrypt"], deprecated = 'auto')    # hashing algorithm

def hash(password: str):
    return pwd_context.hash(password)

def verify(plain_password, hased_password):
    return pwd_context.verify(plain_password, hased_password)