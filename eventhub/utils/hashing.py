import hmac
import hashlib
import secrets


def generate_token() -> str:
    return secrets.token_urlsafe(32)

class TokenHasher:
    SECRET_KEY = b"eventhub_secret_key"

    @classmethod
    def hash_token(cls, token: str) -> str:
        return hmac.new(
            cls.SECRET_KEY,
            token.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    @staticmethod
    def verify_token(token: str, stored_hash: str) -> bool:
        computed_hash = TokenHasher.hash_token(token)
        return hmac.compare_digest(computed_hash, stored_hash)
