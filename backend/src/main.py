from fastapi import FastAPI, HTTPException, WebSocketDisconnect, status, Request, WebSocket, websockets
from fastapi.middleware.cors import CORSMiddleware
from .models import Move, PlayerInfo
from .gameLogic import GameLogic, GameWonError
from .game import Game
from .player import Player
from .matchmaking import Matchmaking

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

matchmaking = Matchmaking()

games = {}
players = {}

currentPlayerToken = 0

@app.post("/api/games/{gameId}/move", status_code=status.HTTP_200_OK)
async def doMove(gameId: int, move: Move):
    global games
    try:
        game:Game = games[gameId]
        game.makeMove(move)
        
        await sendGameData(gameId)
    except GameWonError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has already been won")
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
    

@app.delete("/api/games/{gameId}", status_code=status.HTTP_200_OK)
async def reset(gameId: int):
    global games
    game:Game = games[gameId]
    game.resetGame()

@app.post("/api/games/new/find")
async def findGame(info: PlayerInfo):
    global matchmaking, players
    
    player = players[info.playerToken]
    game:Game = await matchmaking.findGameForPlayer(player)
    
    return {
            "waitingForPlayers": game is None,
            "gameId": game.gameId if game is not None else None
        }

@app.post("/api/games/new/friend")
async def playWithFriend():
    pass

@app.post("/api/games/{gameId}/leave", status_code=status.HTTP_200_OK)
def leaveGame(gameId: int, info: PlayerInfo):
    global games, players

    game:Game = games[gameId]
    player:Player = players[info.playerToken]
    game.removePlayer(player)

@app.get("/api/reset")
def resetBackendServer():
    global games, matchmaking, players
    
    games = {}
    players = {}
    matchmaking.reset()
    
    return "Backend reset"
        
@app.websocket("/api/games/{gameId}/ws")
async def getGameDataWebsocket(ws: WebSocket, gameId: int):
    global games, players

    await ws.accept()
    
    game:Game = games[gameId]
    game.addDataWs(ws)
    
    try:
        await game._sendDataToPlayers()
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        game.removeDataWs(ws)

@app.websocket("/api/games/new/find/ws")
async def getWaitingForPlayersWebsocket(ws: WebSocket, gameId: int):
    global games, players

    await ws.accept()
    
    game:Game = games[gameId]
    game.addDataWs(ws)
    
    try:
        await game._sendDataToPlayers()
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        game.removeDataWs(ws)
    
@app.post("/api/auth/{playerName}")
def auth(playerName: str):
    global players, currentPlayerToken
    
    currentPlayerToken += 1
    
    players[str(currentPlayerToken)] = Player(playerId=currentPlayerToken, playerName=playerName)
    
    return currentPlayerToken
    