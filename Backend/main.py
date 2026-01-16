from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
import database
from auth import router as auth_router
from routes.customer import router as customer_router
from routes.provider import router as provider_router
from routes.tour import router as tour_router
from routes.bookings import router as bookings_router
from routes.admin import router as admin_router

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Tourism App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_router)
app.include_router(customer_router)
app.include_router(provider_router)
app.include_router(tour_router)
app.include_router(bookings_router)
app.include_router(admin_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Tourism App API"}
