"""
Database initialization script
Creates tables and inserts test users
"""
from app.database import engine, Base, SessionLocal
from app.models import User, UserRole
from app.auth import get_password_hash


def init_db():
    """Initialize database with tables and test users"""
    print("🚀 Starting database initialization...")
    
    # Create all tables
    print("📋 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully!")
    
    # Create test users
    db = SessionLocal()
    try:
        print("\n👥 Creating test users...")
        
        # Admin user
        admin = db.query(User).filter(User.email == "admin@company.com").first()
        if not admin:
            admin = User(
                email="admin@company.com",
                username="admin",
                hashed_password=get_password_hash("admin123"),
                role=UserRole.ADMIN,
                is_active=True
            )
            db.add(admin)
            print("  ✓ Created admin user")
        else:
            print("  ⊙ Admin user already exists")
        
        # Account Manager
        am = db.query(User).filter(User.email == "john.am@company.com").first()
        if not am:
            am = User(
                email="john.am@company.com",
                username="john_am",
                hashed_password=get_password_hash("password123"),
                role=UserRole.ACCOUNT_MANAGER,
                is_active=True
            )
            db.add(am)
            print("  ✓ Created account manager user")
        else:
            print("  ⊙ Account manager already exists")
        
        # Delivery Manager
        dm = db.query(User).filter(User.email == "sarah.dm@company.com").first()
        if not dm:
            dm = User(
                email="sarah.dm@company.com",
                username="sarah_dm",
                hashed_password=get_password_hash("password123"),
                role=UserRole.DELIVERY_MANAGER,
                is_active=True
            )
            db.add(dm)
            print("  ✓ Created delivery manager user")
        else:
            print("  ⊙ Delivery manager already exists")
        
        # Project Manager
        pm = db.query(User).filter(User.email == "mike.pm@company.com").first()
        if not pm:
            pm = User(
                email="mike.pm@company.com",
                username="mike_pm",
                hashed_password=get_password_hash("password123"),
                role=UserRole.PROJECT_MANAGER,
                is_active=True
            )
            db.add(pm)
            print("  ✓ Created project manager user")
        else:
            print("  ⊙ Project manager already exists")
        
        db.commit()
        
        print("\n" + "="*60)
        print("🎉 Database initialized successfully!")
        print("="*60)
        print("\n📧 Test User Accounts:")
        print("  1. admin@company.com (Admin) - Password: admin123")
        print("  2. john.am@company.com (Account Manager) - Password: password123")
        print("  3. sarah.dm@company.com (Delivery Manager) - Password: password123")
        print("  4. mike.pm@company.com (Project Manager) - Password: password123")
        print("\n💡 You can now start the API server with: python app/main.py")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during initialization: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_db()