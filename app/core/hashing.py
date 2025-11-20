# import bcrypt

# class Hasher:
#     @staticmethod
#     def hash_password(plain_password: str) -> str:
#         """
#         Hash a plaintext password using bcrypt.
#         """
#         # 1. Convert password string → bytes
#         password_bytes = plain_password.encode('utf-8')

#         # 2. Generate a salt (random)
#         salt = bcrypt.gensalt()

#         # 3. Hash password + salt
#         hashed = bcrypt.hashpw(password_bytes, salt)

#         # 4. Convert bytes → UTF-8 string before storing in DB
#         return hashed.decode('utf-8')

#     @staticmethod
#     def verify_password(plain_password: str, hashed_password: str) -> bool:
#         """
#         Verify a plaintext password against a bcrypt hash.
#         """
#         # Convert input password → bytes
#         plain_bytes = plain_password.encode('utf-8')

#         # Convert stored hash → bytes
#         hashed_bytes = hashed_password.encode('utf-8')

#         # bcrypt does the matching
#         return bcrypt.checkpw(plain_bytes, hashed_bytes)


import bcrypt


class Hasher:
    @staticmethod
    def hash_password(plain_pwd: str)-> str:
        plain_pwd_to_bytes = plain_pwd.encode('utf-8')
        salt = bcrypt.gensalt(rounds=12)
        hashed_pwd = bcrypt.hashpw(plain_pwd_to_bytes, salt)
        return hashed_pwd.decode('utf-8')
    
    @staticmethod
    def verify_password(plain_pwd: str, hashed_pwd: str) -> bool:
        plain_pwd_to_bytes = plain_pwd.encode('utf-8')
        hashed_pwd_to_bytes = hashed_pwd.encode('utf-8')
        return bcrypt.checkpw(plain_pwd_to_bytes, hashed_pwd_to_bytes)
    
    