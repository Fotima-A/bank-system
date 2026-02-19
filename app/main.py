from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from .database import engine, Base, SessionLocal
from .routers import currency
from .services import seed_currencies, update_rates

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(currency.router)

scheduler = BackgroundScheduler()

def scheduled_update():
    db = SessionLocal()
    update_rates(db)
    db.close()

@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    seed_currencies(db)
    db.close()
    scheduler.add_job(scheduled_update, "interval", seconds=60)
    scheduler.start()
