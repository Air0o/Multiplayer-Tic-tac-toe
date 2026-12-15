from fastapi import FastAPI, Response, status
from fastapi.middleware.cors import CORSMiddleware
from .Move import Move

app = FastAPI()

allowed_origins = ["http://localhost:80"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["*"],
    allow_headers=["*"]
)

currentPlayer = "X"

board = [[" ", " ", " "],
         [" ", " ", " "],
         [" ", " ", " "]]

@app.get("/api/test", status_code=status.HTTP_200_OK)
def test():
    return "Test ok"

@app.get("/api/board", status_code=status.HTTP_200_OK)
def getBoard():
    return board

@app.get("/api/player", status_code=status.HTTP_200_OK)
def getPlayer():
    return currentPlayer

@app.post("/api/board/move", status_code=status.HTTP_200_OK)
def doMove(move: Move):
    x = move.x
    y = move.y

    if board[y][x] != " ":
        return

    board[y][x] = currentPlayer

@app.delete("/api/reset", status_code=status.HTTP_200_OK)
def reset():
    board = [[" ", " ", " "],
         [" ", " ", " "],
         [" ", " ", " "]]