

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b973333eae0144248de319bbfea87847-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjgyMDk0OTgsInAiOnsicm9hIjp7Im5zIjpbIjgxNDM5ZTcwLWE2NjUtNDgyNy05ODZlLWViM2YzNjcxYmQ3NyJdfSwicnciOnsibnMiOlsiODE0MzllNzAtYTY2NS00ODI3LTk4NmUtZWIzZjM2NzFiZDc3Il19fSwicmlkIjoiODk1MjUwNDYtNjhmYS00NDUyLTkyMGItZmFiNGIwMjU1NTE2In0.EWF7ZJWlyto3p-PXi1gUegi23Ym4CxuUiBt0eJt-31YW8mT64KTELibD4BntJYNhUM6CqGneggUVNJXpSGEKDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

