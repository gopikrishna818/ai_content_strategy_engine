from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    mongodb_uri: str = Field("mongodb://mongo:27017")
    mongodb_db: str = Field("ai_content_engine")
    jwt_secret: str = Field("change-me")
    jwt_exp_minutes: int = Field(60)
    openai_api_key: str = Field("")
    youtube_api_key: str = Field("")
    reddit_client_id: str = Field("")
    reddit_client_secret: str = Field("")
    twitter_bearer_token: str = Field("")
    redis_url: str = Field("redis://redis:6379/0")

    class Config:
        env_file = ".env"

settings = Settings()
