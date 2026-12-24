from pydantic import BaseModel, Field


class CostResponse(BaseModel):
    id: int
    description: str
    amount: float