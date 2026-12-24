from pydantic import BaseModel, field_serializer, Field


class CostRequestSchema(BaseModel):
    description: str = Field(..., description="Description of the cost")
    amount: float = Field(..., description="Amount of the cost", gt=0)

    @field_serializer("amount")
    def serialize_amount(self, value):
        return round(value, 2)


class CostRequestUpdate(CostRequestSchema):
    pass
