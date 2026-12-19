from fastapi import FastAPI, HTTPException, WebSocketDisconnect, status, Request, WebSocket, websockets
from fastapi.middleware.cors import CORSMiddleware
from .models import Move, PlayerInfo
from .gameLogic import GameLogic, GameWonError
from .game import Game
from .player import Player
from .matchmaking import Matchmaking
from .customExceptions import ForeignPlayerException

from starlette.websockets import WebSocketDisconnected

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
        await game.makeMove(move)
    
    except GameWonError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has already been won")
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
    

@app.delete("/api/games/{gameId}", status_code=status.HTTP_200_OK)
async def resetGame(gameId: int, playerInfo: PlayerInfo):
    global games
    game:Game = games[gameId]
    player:Player = players[playerInfo.player_token]
    
    try:
        await game.playerAskedToReset(player)
    except ForeignPlayerException:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)

@app.websocket("/api/games/find")
async def findGame(ws: WebSocket, player_token: str):
    global matchmaking, players
    
    await ws.accept()
    
    player:Player = players[player_token]
    player.setMatchmakingWs(ws)
    game:Game = await matchmaking.findGameForPlayer(player)
    
    if game is not None:
        games[game.gameId] = game
    
    try:
        while True:
            await ws.receive_text()
    except (WebSocketDisconnect, WebSocketDisconnected):
        await matchmaking.disconnectPlayer(player)

@app.post("/api/games/new/friend")
async def playWithFriend():
    pass

@app.post("/api/games/{gameId}/leave", status_code=status.HTTP_200_OK)
async def leaveGame(gameId: int):
    global games, players

    game:Game = games[gameId]
    
    await game.end(reason="a player left the game")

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
async def getMatchmakingWebsocket(ws: WebSocket, gameId: int):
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
    
    players[str(currentPlayerToken)] = Player(playerId=str(currentPlayerToken), playerName=playerName)
    
    return str(currentPlayerToken)
    