import random
from contextlib import asynccontextmanager
from typing import List

from fastapi import FastAPI, status, HTTPException, Path, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db, Cost
from requests.cost_request import CostRequestSchema, CostRequestUpdate
from resposes.cost_respose import CostResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        print("starting lifespan")
        Base.metadata.create_all(engine)
        yield
        print("finished lifespan")
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


app = FastAPI(lifespan=lifespan)
costs = []


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/items", status_code=status.HTTP_201_CREATED, response_model=CostResponse)
def create_item(request: CostRequestSchema, db: Session = Depends(get_db)):
    new_cost = Cost(id=random.randint(1, 1000), description=request.description, amount=request.amount)
    db.add(new_cost)
    db.commit()
    db.refresh(new_cost)
    return new_cost


@app.get("/items", status_code=status.HTTP_200_OK, response_model=List[CostResponse])
def get_items(db: Session = Depends(get_db)):
    costs = db.query(Cost).all()
    return costs


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=CostResponse)
def get_price_with_id(item_id: int = Path(), db: Session = Depends(get_db)):
    cost = db.query(Cost).filter(Cost.id == item_id).one_or_none()
    if cost:
        return cost
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.put("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=CostResponse)
def update_item(request: CostRequestUpdate, item_id: int = Path(), db: Session = Depends(get_db)):
    cost = db.query(Cost).filter(Cost.id == item_id).one_or_none()
    if cost:
        cost.description = request.description
        cost.amount = request.amount
        db.add(cost)
        db.commit()
        db.refresh(cost)
        return cost
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int = Path(), db: Session = Depends(get_db)):
    cost = db.query(Cost).filter(Cost.id == item_id).one_or_none()
    if cost:
        db.delete(cost)
        db.commit()
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
