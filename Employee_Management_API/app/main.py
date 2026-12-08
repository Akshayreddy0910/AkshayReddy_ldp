from fastapi import FastAPI
from .database import Base, engine
from .constants import APP_TITLE, HOME_PATH, HOME_MESSAGE
from .routes.employees import router as employee_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=APP_TITLE)
app.include_router(employee_router)


@app.get(HOME_PATH)
def home():
    return {"message": HOME_MESSAGE}
