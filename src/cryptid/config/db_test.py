import os

from sqlalchemy import Column, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

SQLALCHEMY_DATABASE_URL = f"sqlite:///{os.getcwd()}/test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},  # required for SQLite
)

Base = declarative_base()


class Explorer(Base):
    __tablename__ = "explorers"

    name = Column(String, primary_key=True, index=True)
    country = Column(String, index=False)
    description = Column(String, index=False)


SessionLocal = sessionmaker(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    db: Session = next(get_db())
    explorer: Explorer = Explorer(
        name="Ollama", country="BE", description="Foundational LLM Model"
    )

    explorers = db.query(Explorer).all()
    if explorers:
        db.delete(explorers[0])

    db.add(explorer)
    db.commit()
    db.refresh(explorer)

    print(db.query(Explorer).all())
