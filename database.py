

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-33f92e71db0449a084f7a0bb91c94a4c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU3MjAzMDksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ3MTJkLThmMDEtNzZiNS1hMzc5LTQxN2MwY2RjZWYxZSJdfSwicnciOnsibnMiOlsiMDE5ZDcxMmQtOGYwMS03NmI1LWEzNzktNDE3YzBjZGNlZjFlIl19fSwicmlkIjoiZTBmN2NmNTEtODE0MC00NjQwLTg1YzItNmI2MjdiYTUzMTRkIn0.d21WP2J7qC_vGKslhJRxFNzNPV9x3ynbJ_dLH5ENA_O6U4c__Z2zGEb8tiV323uQSzNIyxwFFYG3UIb5ofZeAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

