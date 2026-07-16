import csv
from sqlmodel import Session,select,SQLModel
from app.database import engine
from app.models.destinations import Destination,DestinationMetric

def run_seed():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        with open("app/seed/destinations_seed.csv") as f:
            reader=csv.DictReader(f)
            for row in reader:
                stmt=select(Destination).where(Destination.name == row["name"])
                destination=session.exec(stmt).first()

                if not destination:
                    destination=Destination(
                        name=row["name"],
                        country=row["state"],
                        region=row["region"],
                        best_season=row["best_season"],
                    )
                    session.add(destination)
                    session.commit()
                    session.refresh(destination)
                metric=DestinationMetric(
                    destination_id=destination.id,
                    year=int(row["year"]),
                    avg_cost_per_day=float(row["cost_per_day"]),
                    popularity_score=float(row["popularity_score"]),
                    safety_score=float(row["safety_score"]),
                    weather_score=float(row["weather_score"]),
                )
                session.add(metric)
        session.commit()
    print("seed comleted")

if __name__ == "__main__":
    run_seed()