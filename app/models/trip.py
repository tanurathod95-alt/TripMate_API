from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import date, datetime

class Trip(SQLModel,table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id:int=Field(foreign_key="user.id")
    destination_id:int=Field(foreign_key="destination.id")
    start_date:date
    end_date:date
    budget:float
    ai_itinerary:Optional[str]=None
    created_at:datetime=Field(default_factory=datetime.utcnow)