from .gameLogic import GameLogic
from .player import Player
from .models import Move

from fastapi import WebSocket

class Game():
    
    def __init__(self, gameId:str, gameName:str = "[game name]"):
        self.gameId = gameId
        self.gameName = gameName
        
        self.playerX = None
        self.playerO = None

        self.gameLogic = GameLogic()
        
        self.dataWss = []
        
    def addPlayer(self, player: Player):
        if self.playerX is None:
            self.playerX = player
            return True
        elif self.playerO is None:
            self.playerO = player
            return True
        else:
            return False
                
    def removePlayer(self, player: Player):
        if self.playerX == player:
            self.playerX = None
            return True
        elif self.playerO == player:
            self.playerO = None
            return True
        else:
            return False
        
    def resetGame(self):
        self.gameLogic.reset()
        self._sendDataToPlayers()
        
    def makeMove(self, move:Move):
        self.gameLogic.make_move(move.x, move.y)
        self._sendDataToPlayers()
        
    async def _sendDataToPlayers(self):
        for ws in self.dataWss:
            await ws.send_json(self.gameLogic.getData())
    
    def addDataWs(self, ws:WebSocket):
        self.dataWss.append(ws)
        
    def removeDataWs(self, ws:WebSocket):
        self.dataWss.remove(ws)