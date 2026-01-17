

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-88bc09a08a5f4987b79a4c773df3c3fb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg2NTA2MzAsInAiOnsicm9hIjp7Im5zIjpbIjY0NjE2YThjLTcxMWMtNDgxNS1hMDkzLTQyZjE2NmEzNjU0OSJdfSwicnciOnsibnMiOlsiNjQ2MTZhOGMtNzExYy00ODE1LWEwOTMtNDJmMTY2YTM2NTQ5Il19fSwicmlkIjoiZTlkNTQyNDgtMzVmZC00M2FhLThkNGYtMjQxNjMyZDg0ZTNhIn0.QOtHk60D0ZSywIMN5fa9ZphBpFUfpVL98hGHxEKsoKdTTpjqUNmv2wkNTm5cO9baEeCkWenZCBLV-Bpklb8NDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

