from .game import Game
from .player import Player

class Matchmaking():
    
    def __init__(self):
        self.players = []
        self.games = {}
        self.currentGameId = 0
        
    
    async def findGameForPlayer(self, player: Player) -> Game:
        if len(self.players) < 1:
            self.players.append(player)
            return None
        
        otherPlayer:Player = self.players.pop()
        
        game = self.createGame()
        game.addPlayer(player)
        game.addPlayer(otherPlayer)
        
        return game
        
        
    def createGame(self) -> Game:
        self.currentGameId += 1
        return Game(gameId=self.currentGameId)
    
    def reset(self):
        self.players = []
        self.games = {}
        self.currentGameId = 0
        