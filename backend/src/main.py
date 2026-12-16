from fastapi import FastAPI, HTTPException, WebSocketDisconnect, status, Request, WebSocket, websockets
from fastapi.middleware.cors import CORSMiddleware
from .models import Move, GameCreateInfo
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
players = {}

currentGameId = 0
gameInfos = {}
gameObjects = {}

gameDataSockets = {}
gamesListSockets = []

@app.get("/api/games/{gameId}", status_code=status.HTTP_200_OK)
def getGameData(gameId: int):
    return gameInfos[gameId].getData()

@app.post("/api/games/{gameId}/move", status_code=status.HTTP_200_OK)
async def doMove(gameId: int, move: Move):
    global gameObjects
    try:
        gameObjects[gameId].make_move(move.x, move.y)
        
        await sendGameData(gameId)
    except GameWonError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The game has already been won")
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
    

@app.delete("/api/games/{gameId}", status_code=status.HTTP_200_OK)
async def reset(gameId: int):
    global gameObjects
    gameObjects[gameId].reset()
    await sendGameData(gameId)

@app.post("/api/games")
async def createGame(info: GameCreateInfo):
    global currentGameId, gameInfos, players
    
    if info.ownerToken not in players.keys():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
    currentGameId += 1
    
    gameInfos[currentGameId] = {
            "gameId": currentGameId,
            "gameName": info.gameName
        }
    gameObjects[currentGameId] = GameLogic()
    
    await sendGameLists()
        
    return gameInfos[currentGameId]
    
@app.post("/api/games/{gameId}/join")
def joinGame(gameId: int):
    global gameInfos
    return gameInfos[gameId]

@app.post("/api/games/{gameId}/leave")
def leaveGame(gameId: int):
    return gameId

@app.get("/api/reset")
def resetBackendServer():
    global gameInfos, players, currentPlayerId, currentGameId
    gameInfos = {}
    players = {}
    currentGameId = 0
    currentPlayerId = 0
    
    return "Backend reset"
    
@app.websocket("/api/games/list/ws")
async def getGamesListWebsocket(ws: WebSocket):
    global gameInfos, gamesListSockets

    await ws.accept()
    gamesListSockets.append(ws)
    
    try:
        await ws.send_json(list(gameInfos.values()))
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        gamesListSockets.remove(ws)
        
@app.websocket("/api/games/{gameId}/ws")
async def getGameDataWebsocket(ws: WebSocket, gameId: int):
    global gameInfos, gameDataSockets

    await ws.accept()
    if gameId not in gameDataSockets.keys():
        gameDataSockets[gameId] = []
        
    gameDataSockets[gameId].append(ws)
    
    try:
        await ws.send_json(gameObjects[gameId].getData())
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        gameDataSockets[gameId].remove(ws)
        
        
async def sendGameData(gameId: int):
    global gameDataSockets, gameInfos
    
    for ws in gameDataSockets[gameId]:
        await ws.send_json(gameObjects[gameId].getData())
    
async def sendGameLists():
    global gamesListSockets, gameInfos
    
    for ws in gamesListSockets:
        await ws.send_json(list(gameInfos.values()))
    
@app.post("/api/auth/{playerName}")
def auth(playerName: str):
    global currentPlayerId, players
    
    #if playerName in players.values():
    #    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un giocatore con questo nome sta già giocando")
    
    currentPlayerId += 1
    
    players[str(currentPlayerId)] = playerName
    
    return currentPlayerId
    