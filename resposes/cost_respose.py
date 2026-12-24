from pydantic import BaseModel


class CostResponse(BaseModel):
    id: int
    description: str
    amount: float
