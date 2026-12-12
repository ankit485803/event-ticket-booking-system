
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Event Ticket Booking System API"
    API_V1_PREFIX: str = "/api"
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "event_booking_db"
    TEST_DATABASE_NAME: str = "event_booking_test_db"
    JWT_SECRET_KEY: str = "change-this-super-secret-key-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
