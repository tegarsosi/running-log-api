from sqlalchemy.orm import Session
from .models import Activity
from .schemas import ActivityCreate, ActivityUpdate

def get_activity(db: Session, activity_id: int) -> Activity | None:
    return db.query(Activity).filter(Activity.id == activity_id).first()

def get_activities(db: Session) -> list[Activity]:
    return db.query(Activity).all()

def create_activity(db: Session, activity: ActivityCreate) -> Activity:
    db_activity = Activity(**activity.model_dump())
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

def update_activity(db: Session, activity_id: int, activity: ActivityUpdate) -> Activity | None:
    db_activity = get_activity(db, activity_id) # fetch existing
    for field, value in activity.model_dump(exclude_unset=True).items():
        setattr(db_activity, field, value) # update each field
    db.commit()
    db.refresh(db_activity)
    return db_activity

def delete_activity(db: Session, activity_id: int) -> None:
    db_activity = get_activity(db, activity_id)
    db.delete(db_activity)
    db.commit()
