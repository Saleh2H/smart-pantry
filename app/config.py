from pathlib import Path


class Settings:
    project_name: str = "Smart Pantry API"
    database_url: str = f"sqlite:///{Path('smart_pantry.db')}"
    secret_key: str = "change-this-secret-key-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30


settings = Settings()
