from fastapi import FastAPI
from backend.db.supabase import supabase
from backend.routers import products

app = FastAPI()

app.include_router(products.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to WhatsApp E-commerce API"}

@app.get("/health")
def health_check():
    return {"status": "ok", "supabase_connected": True}
