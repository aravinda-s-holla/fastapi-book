class AuthError(Exception):
    "Base error"

class InvalidCredentialsError(AuthError):
    pass

class DataIntegrityError(Exception):
    "Base data integrity error"
    pass