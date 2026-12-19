from pydantic import BaseModel

class PlayerInfo(BaseModel):
    player_token: str

class Move(BaseModel):
    x: int
    y: int
    player_token: str