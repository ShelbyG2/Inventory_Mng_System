""" APP ENTRY POINT """
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import create_tables, SessionLocal
from app.core.security import safe_password_hash
from app.models.user import User
from app.routes import auth, users, items, transactions, reports, search

""" APP INITIALIZATION """
app = FastAPI(title="Inventory API")

""" CORS CONFIGURATION """
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

""" ON STARTUP EVENT SETUP """
@app.on_event("startup")
def startup():
    create_tables()
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.role == "admin").first()
        if not admin:
            default_admin = User(username="BimtechAdmin", hashed_password=safe_password_hash("Simo2025"), role="admin")
            db.add(default_admin)
            db.commit()
            print("Created default admin: username=BimtechAdmin password=Simo2025 (change it!)")
    finally:
        db.close()

""" ROUTER REGISTRATION """
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)
app.include_router(transactions.router)
app.include_router(reports.router)
app.include_router(search.router)

"""DEFAULT PAGE"""
@app.get("/")
def root():
    return {"msg": "Inventory API - visit /docs for interactive API docs"}
