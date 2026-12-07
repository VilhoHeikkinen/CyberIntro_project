# Used this as an example: https://github.com/RealOrangeOne/django-plaintext-password

from django.contrib.auth.hashers import BasePasswordHasher

class PlainTextPasswordHasher(BasePasswordHasher):
    algorithm = "plaintext"
    
    def encode(self, password, salt):
        return f"{self.algorithm}${password}"
    
    def verify(self, password, encoded):
        algorithm, stored_password = encoded.split("$", 1)
        return password == stored_password
    
    def safe_summary(self, encoded):
        algorithm, stored_password = encoded.split("$", 1)
        return {"algorithm": algorithm, "password": stored_password}
    
    def must_update(self, encoded):
        return False