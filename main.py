from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session
DATABASE_URL = "mysql+pymysql://root:Dnam14012006!@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class InventoryModel(Base):
    __tablename__ = "inventories"
    id = Column(Integer, primary_key=True)
    warehouse_code = Column(String(50), unique=True, nullable=False)
    location = Column(String(100), nullable=False)
    
app = FastAPI()
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post ("/inventories")
def create_inventory (inventory: InventoryModel, db: Session = Depends(get_db)):
    check_exists = db.query(InventoryModel).filter(InventoryModel.warehouse_code == InventoryModel.warehouse_code).first()
    if check_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    
    new_inventory = InventoryModel(warehouse_code = inventory.warehouse_code, location = inventory.location)
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    
    return {
        "message": "Them thanh cong",
        "data": new_inventory
    }
    
