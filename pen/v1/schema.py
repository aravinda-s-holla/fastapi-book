from pydantic import BaseModel, ConfigDict


class PenBase(BaseModel):
    name: str
    brand: str
    price: float


class PenRead(PenBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
