from fastapi import FastAPI, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from .Move import Move
import logging
import time

app = FastAPI()

logger = logging.getLogger("uvicorn")

request_count = 0
start_time = time.monotonic()

@app.middleware("http")
async def log_request_rate(request: Request, call_next):
    global request_count, start_time
    
    request_count+=1
    
    now = time.monotonic()

    if now - start_time >= 1:
        logger.info(f"{request_count} req/s")
        request_count = 0
        start_time = now
        
    return await call_next(request)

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

won = False

def checkWon():
    for row in board:
        if row[0] != " " and row[0] == row[1] == row[2]:
            return True

    for column in range(3):
        if board[0][column] != " " and board[0][column] == board[1][column] == board[2][column]:
            return True

    if board[0][0] != " " and board[0][0] == board[1][1] == board[2][2]:
        return True

    if board[0][2] != " " and board[0][2] == board[1][1] == board[2][0]:
        return True

    return False

@app.get("/api/board", status_code=status.HTTP_200_OK)
def getBoard():
    return board

@app.get("/api/player", status_code=status.HTTP_200_OK)
def getPlayer():
    return currentPlayer

@app.get("/api/game/finished", status_code=status.HTTP_200_OK)
def getWon():
    return won

@app.post("/api/board/move", status_code=status.HTTP_200_OK)
def doMove(move: Move):
    global currentPlayer, won

    x = move.x
    y = move.y

    if won:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has already been won")

    if board[y][x] != " ":
        return

    board[y][x] = currentPlayer
    won = checkWon()
    if not won:
        currentPlayer = "O" if currentPlayer == "X" else "X"

@app.delete("/api/reset", status_code=status.HTTP_200_OK)
def reset():
    global board, currentPlayer, won
    board = [[" ", " ", " "],
         [" ", " ", " "],
         [" ", " ", " "]]
    currentPlayer = "X"
    won = False