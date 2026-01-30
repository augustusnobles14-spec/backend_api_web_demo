from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from db_queries import fetch_movements, insert_movement

app = FastAPI(title="Backend API Web Demo", version="1.0.0")

class MovementCreate(BaseModel):
    description: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0)
    movement_type: str = Field(min_length=3, max_length=10) #INCOME/EXPENSE
    
@app.get("/")
def health():
    return{"status":"ok"}

@app.get("/movements")
def get_movements():
    rows = fetch_movements()
    return[
        {
            "id": r[0],
            "description": r[1],
            "amount": float(r[2]),
            "movement_type": r[3],
            "created_at": r[4],
        }
        for r in rows
    ]
    
@app.post("/movements")
def create_movements(payload: MovementCreate):
    movement_type = payload.movement_type.upper()
    if movement_type not in ("INCOME","EXPENSE"):
        raise HTTPException(status_code=400, detail="movement_type must be INCOME or EXPENSE")
    
    row = insert_movement(payload.description, payload.amount, payload.movement_type)
    
    return {
        "id": row[0],
        "description": row[1],
        "amount": float(row[2]),
        "movement_type": row[3],
        "created_at": row[4],
    }
    