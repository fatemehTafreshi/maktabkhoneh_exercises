import random
from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, status, HTTPException


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        print("starting lifespan")
        yield
        print("finished lifespan")
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


app = FastAPI(lifespan=lifespan)

costs = []


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(description: str = Body(), amount: float = Body()):
    cost = {"id": random.randint(1, 1000),
            "description": description,
            "amount": amount}
    costs.append(cost)
    return cost


@app.get("/items", status_code=status.HTTP_200_OK)
def get_items():
    return costs


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK)
def get_price_with_id(item_id: int):
    for cost in costs:
        if cost["id"] == item_id:
            return cost

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.put("/items/{item_id}", status_code=status.HTTP_200_OK)
def update_item(item_id: int, description: str = Body(), amount: float = Body()):
    for cost in costs:
        if cost['id'] == item_id:
            cost['description'] = description
            cost['amount'] = amount
            return cost
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    for cost in costs:
        if cost['id'] == item_id:
            costs.remove(cost)
