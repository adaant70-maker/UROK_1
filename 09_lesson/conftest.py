import os
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Параметры подключения к БД (можно вынести в переменные окружения)
DB_URL = os.getenv("TEST_DB_URL", "postgresql+psycopg2://user:password@localhost:5432/test_db")

@pytest.fixture(scope="session")
def engine():
    engine = create_engine(DB_URL, echo=False)
    # Создаём таблицы для тестовой сессии (если нужно)
    from models import Base
    Base.metadata.create_all(engine)
    yield engine
    # При необходимости можно дропнуть таблицы после сессии
    # Base.metadata.drop_all(engine)

@pytest.fixture
def session(engine):
    SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = SessionLocal()
    try:
        yield session
    finally:
        # Откат всех изменений в этой сессии
        session.rollback()
        session.close()