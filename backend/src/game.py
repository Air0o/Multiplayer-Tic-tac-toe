from .gameLogic import GameLogic
from .player import Player
from .models import Move
from .customExceptions import WrongPlayerException, ForeignPlayerException
from fastapi import WebSocket

class Game():
    
    def __init__(self, gameId:str, gameName:str = "[game name]"):
        self.gameId = gameId
        self.gameName = gameName
        
        self.playerX = None
        self.playerO = None

        self.gameLogic = GameLogic()
        
        self.dataWss = []
        
        self.resetRequestX = False
        self.resetRequestO = False
        
        self.sessionTerminated = False
        self.sessionTerminatedReason = ""
        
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
        
    async def playerAskedToReset(self, player:Player):
        
        playerSign = self.getPlayerSign(player)
        
        if playerSign == "X":
            self.resetRequestX = not self.resetRequestX
        elif playerSign == "O":
            self.resetRequestO = not self.resetRequestO
        else:
            raise ForeignPlayerException()
        
        if self.resetRequestX and self.resetRequestO:
            self._resetGame()
            self.resetRequestX = False
            self.resetRequestO = False
        
        await self._sendDataToPlayers()
            
        
    def _resetGame(self):
        self.gameLogic.reset()
        self._sendDataToPlayers()
        
    async def makeMove(self, move:Move):
        
        correctPlayer = (move.player_token == self.playerX.playerId and self.gameLogic.getCurrentPlayerSign() == "X") or \
            (move.player_token == self.playerO.playerId and self.gameLogic.getCurrentPlayerSign() == "O")
        
        if not correctPlayer:
            raise WrongPlayerException()
        
        self.gameLogic.make_move(move.x, move.y)
        await self._sendDataToPlayers()
        
    async def _sendDataToPlayers(self):
        data = {
            "board": self.gameLogic.getBoard(),
            "current_player_sign": self.gameLogic.getCurrentPlayerSign(),
            "finished": self.gameLogic.getFinished(),
            "reset_request_x": self.resetRequestX,
            "reset_request_o": self.resetRequestO,
            "session_terminated": self.sessionTerminated,
            "session_terminated_reason": self.sessionTerminatedReason
        }
        
        for ws in self.dataWss:
            await ws.send_json(data)
    
    def addDataWs(self, ws:WebSocket):
        self.dataWss.append(ws)
        
    def removeDataWs(self, ws:WebSocket):
        self.dataWss.remove(ws)
        
    def getPlayerSign(self, player: Player):
        if player == self.playerX:
            return "X"
        elif player == self.playerO:
            return "O"
        return None
    
    async def end(self, reason:str = ""):
        self.sessionTerminatedReason = reason
        self.sessionTerminated = True
        await self._sendDataToPlayers()