from sqlmodel import Session,select,func
from app.models.destinations import Destination,DestinationMetric

def get_overall_trending(session:Session):
    statement=(
        select(
            Destination.name,
            func.avg(DestinationMetric.avg_cost_per_day).label("cost"),
            func.avg(DestinationMetric.popularity_score).label("popularity"),
            func.avg(DestinationMetric.safety_score).label("safety"),
            func.avg(DestinationMetric.weather_score).label("weather")
        )
        .join(DestinationMetric,Destination.id == DestinationMetric.destination_id)
        .group_by(Destination.name)
    )
    results=session.exec(statement).all()
    ranked=[]
    for name,cost,popularity,safety,weather  in results:
        score=(popularity*0.40)+(weather*0.25)+(safety*0.20)-(cost/100*0.15)
        ranked.append({"destination":name,"trend_score":round(score,2)})

    ranked.sort(key=lambda x:x["trend_score"],reverse=True)
    return ranked
        