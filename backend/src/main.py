from fastapi import FastAPI, HTTPException, WebSocketDisconnect, status, Request, WebSocket, websockets
from fastapi.middleware.cors import CORSMiddleware
from .domain.models import Move, PlayerInfo
from .gameLogic import GameLogic, GameWonError
from .game import Game
from .player import Player
from .matchmaking import Matchmaking
from .domain.customExceptions import ForeignPlayerException
from starlette.websockets import WebSocketDisconnected
from .utils import getPlayerNames
app = FastAPI()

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

@app.get("/api/dev/dashboard")
def devDashboard():
    return {
        "game_count": len(games.keys()),
        "player_count": len(players.keys()),
        "player_names": getPlayerNames(players.values())
    }

@app.get("/api/dev/reset")
def resetBackendServer():
    global games, matchmaking, players
    
    games = {}
    players = {}
    matchmaking.reset()
    
    return "Backend reset"

@app.post("/api/games/{gameId}/move", status_code=status.HTTP_200_OK)
async def doMove(gameId: int, move: Move):
    global games
    try:
        game:Game = games[gameId]
        await game.makeMove(move)
    except GameWonError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has finished")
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
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You cannot request to restart a game you are not playing")

@app.websocket("/api/games/find")
async def findGame(ws: WebSocket, player_token: str):
    global matchmaking, players
    
    await ws.accept()
    
    player:Player = players[player_token]
    player.setMatchmakingWs(ws)
    game:Game = await matchmaking.findGameForPlayer(player)

    #game is None when the player is waiting for someone else
    #this way it is added only once per player
    if game is not None:
        games[game.gameId] = game

    #When a player leaves while waiting WebSocketDisconnect is raised
    #When the game starts Player closes the ws raising WebSocketDisconnected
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
    
    await game.terminateSession(reason="a player left the game")
    
    games.pop(gameId)

        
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
    
@app.websocket("/api/auth/{playerName}")
async def authWebSocket(ws: WebSocket, playerName: str):
    global players, currentPlayerToken

    await ws.accept()

    currentPlayerToken += 1
    token = str(currentPlayerToken)
    
    players[token] = Player(playerId=token, playerName=playerName)

    try:
        await ws.send_json({"player_token" : token})
        while True:
            await ws.receive_text()
    except (WebSocketDisconnect, WebSocketDisconnected):
        players.pop(token)
    