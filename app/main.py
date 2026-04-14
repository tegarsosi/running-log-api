from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .crud import get_activities, get_activity, create_activity, update_activity, delete_activity
from .schemas import ActivityCreate, ActivityUpdate, ActivityResponse 
from .database import Base, engine, SessionLocal

app = FastAPI(title="Running Log API")

# This creates the DB tables on startup
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/activities/", response_model=list[ActivityResponse])
def list_activities(db: Session = Depends(get_db)):
    return get_activities(db)

@app.get("/activities/{activity_id}", response_model=ActivityResponse)
def read_activity(activity_id: int, db: Session = Depends(get_db)):
    activity_item = get_activity(db, activity_id)
    if activity_item is None:
        raise HTTPException(status_code=404, detail="Activity not found")
    return activity_item

@app.post("/activities/", response_model=ActivityResponse, status_code=201)
def create_activity_route(activity: ActivityCreate, db: Session = Depends(get_db)):
    return create_activity(db, activity)

@app.put("/activities/{activity_id}", response_model=ActivityResponse)
def update_activity_route(activity_id: int, activity: ActivityUpdate, db: Session = Depends(get_db)):
    activity_item = get_activity(db, activity_id)
    if activity_item is None:
        raise HTTPException(status_code=404, detail="Activity not found")
    return update_activity(db, activity_id, activity)

@app.delete("/activities/{activity_id}", status_code=204)
def delete_activity_route(activity_id: int, db: Session = Depends(get_db)):
    activity_item = get_activity(db, activity_id)
    if activity_item is None:
        raise HTTPException(status_code=404, detail="Activity not found")
    delete_activity(db, activity_id)