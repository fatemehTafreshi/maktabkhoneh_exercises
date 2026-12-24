from fastapi.openapi.models import Schema
from pydantic import BaseModel, Field, field_serializer


class CostRequestSchema(BaseModel):
    description: str=Field(...,description="description of cost")
    amount: float=Field(...,description="amount of cost")

    @field_serializer("amount")
    def serialize_amount(self,value):
        return round(value,2)

class CostRequestUpdate(CostRequestSchema):
    pass
