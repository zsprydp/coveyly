import sys
import os

# Fix the import path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now import after path is fixed
from src.database import engine, Base
from src.models.base import User
from src.auth.service import AuthService
from sqlalchemy.orm import Session

def setup_database():
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Database tables created!")
    
    # Create admin user
    with Session(engine) as db:
        admin = db.query(User).filter(User.email == "admin@coveyly.com").first()
        if not admin:
            admin = User(
                email="admin@coveyly.com",
                hashed_password=AuthService.get_password_hash("admin123"),
                full_name="Admin User",
                role="admin",
                is_active=True,
                is_verified=True
            )
            db.add(admin)
            db.commit()
            print("Admin user created!")
            print("Email: admin@coveyly.com")
            print("Password: admin123")
        else:
            print("Admin already exists!")

if __name__ == "__main__":
    setup_database()