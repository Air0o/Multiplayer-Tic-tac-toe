from pydantic import BaseModel

class PlayerInfo(BaseModel):
    playerToken: str

class Move(BaseModel):
    x: int
    y: int