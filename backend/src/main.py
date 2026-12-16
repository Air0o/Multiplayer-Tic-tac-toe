from fastapi import FastAPI, HTTPException, WebSocketDisconnect, status, Request, WebSocket, websockets
from fastapi.middleware.cors import CORSMiddleware
from .Move import Move
from .gameLogic import GameLogic, GameWonError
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

currentPlayerId = 0
players = []

currentGameId = 0
games = {}

gamesListSockets = []

@app.get("/api/games/{gameId}/board", status_code=status.HTTP_200_OK)
def getBoard(gameId: int):
    return games[gameId].get_board()

@app.get("/api/games/{gameId}/turn", status_code=status.HTTP_200_OK)
def getTurn(gameId: int):
    return games[gameId].get_player()

@app.get("/api/games/{gameId}/finished", status_code=status.HTTP_200_OK)
def getWon(gameId: int):
    return games[gameId].get_won()

@app.post("/api/games/{gameId}/move", status_code=status.HTTP_200_OK)
def doMove(gameId: int, move: Move):
    try:
        games[gameId].make_move(move.x, move.y)
    except GameWonError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has already been won")
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

@app.delete("/api/games/{gameId}", status_code=status.HTTP_200_OK)
def reset(gameId: int):
    global games
    games[gameId].reset()
    
    
@app.get("/api/games")
def getGamesList():
    global games
    
    return list(games.keys())


@app.post("/api/games")
async def createGame():
    global currentGameId, games
    
    currentGameId += 1
    
    games[currentGameId] = GameLogic()
    
    for ws in gamesListSockets:
        await ws.send_json(list(games.keys()))
        
    return currentGameId
    
@app.post("/api/games/{gameId}/join")
def joinGame(gameId: int):
    return gameId
    
@app.get("/api/player/auth")
def getPlayerId():
    global currentPlayerId
    
    currentPlayerId += 1
    players.append(currentPlayerId)
    return currentPlayerId

@app.post("/api/games/{gameId}/leave")
def leaveGame(gameId: int):
    return gameId

@app.get("/api/reset")
def resetBackendServer():
    global games, players, currentPlayerId, currentGameId
    games = {}
    players = []
    currentGameId = 0
    currentPlayerId = 0
    
@app.websocket("/api/games/ws")
async def gamesListWebsocket(ws: WebSocket):
    global games, gamesListSockets

    await ws.accept()
    gamesListSockets.append(ws)
    
    try:
        await ws.send_json(list(games.keys()))
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        gamesListSockets.remove(ws)
    