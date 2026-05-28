from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import engine, Base, get_db
from models import user_model

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "FastAPI is running"}

@app.get("/users")
def get_users(db: Session = Depends(get_db)):

    try:
        users = db.query(user_model.User).all()
        return {"status": "Connected postgres successfully","users":users}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))