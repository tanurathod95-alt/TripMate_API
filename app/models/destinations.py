from sqlmodel import SQLModel , Field, Relationship
from typing import Optional ,List

class Destination(SQLModel,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    name:str
    country:str
    region:str
    best_season:str
    metrics:List["DestinationMetric"]=Relationship(back_populates="destination")

class DestinationMetric(SQLModel,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    destination_id:int=Field(foreign_key="destination.id")
    year:int
    avg_cost_per_day:float
    popularity_score:float
    safety_score:float
    weather_score:float
    destination:Optional[Destination]=Relationship(back_populates="metrics")