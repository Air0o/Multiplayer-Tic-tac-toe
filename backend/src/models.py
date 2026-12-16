from pydantic import BaseModel

class GameCreateInfo(BaseModel):
    gameName: str
    ownerToken: str

class Move(BaseModel):
    x: int
    y: int