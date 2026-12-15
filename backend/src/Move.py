from pydantic import BaseModel

class Move(BaseModel):
    x: int
    y: int