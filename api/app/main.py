import time
from fastapi import FastAPI
from app.core.database import engine, Base
from app.routers import students, scores

app = FastAPI(
    title="EGE Score Service",
    version="1.0",
)


@app.on_event("startup")
def on_startup():
    retries = 10
    for i in range(retries):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Database connected, tables created")
            break
        except Exception as e:
            print(f"⏳ DB not ready ({i + 1}/{retries}), retrying...")
            time.sleep(2)
    else:
        raise RuntimeError("❌ Database is not available")


app.include_router(students.router)
app.include_router(scores.router)
