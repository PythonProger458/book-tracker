import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    redis_url: str
    cache_ttl_second: int
    cache_movie_key: str
    cors_allowed_origins: list[str]


def get_settings() -> Settings:
    return Settings(
        DATABASE_URL=os.getenv(
            'DATABASE_URL',
            'postgresql+psycopg://postgres:admin@postgres:5432/postgres',
        ),
        redis_url=os.getenv('REDIS_URL', 'redis://redis:6379/0'),
        cors_allowed_origins=['*'],
        cache_ttl_second=3600,
        cache_movie_key='cache_movie_key',
    )
