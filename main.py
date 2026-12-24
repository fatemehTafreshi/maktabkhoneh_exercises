import random
from contextlib import asynccontextmanager
from typing import List

from fastapi import FastAPI, status, HTTPException, Path

from database import Base, engine
from requests.CostRequest import CostRequestSchema, CostRequestUpdate
from resposes.CostResponse import CostResponse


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
def create_item(request: CostRequestSchema):
    cost = {"id": random.randint(1, 1000),
            "description": request.description,
            "amount": request.amount}
    costs.append(cost)
    return cost


@app.get("/items", status_code=status.HTTP_200_OK, response_model=List[CostResponse])
def get_items():
    return costs


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=CostResponse)
def get_price_with_id(item_id: int = Path()):
    for cost in costs:
        if cost["id"] == item_id:
            return cost

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.put("/items/{item_id}", status_code=status.HTTP_200_OK, response_model=CostResponse)
def update_item(request: CostRequestUpdate, item_id: int = Path()):
    for cost in costs:
        if cost['id'] == item_id:
            cost['description'] = request.description
            cost['amount'] = request.amount
            return cost
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int = Path()):
    for cost in costs:
        if cost['id'] == item_id:
            costs.remove(cost)
