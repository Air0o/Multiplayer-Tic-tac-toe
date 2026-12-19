from .game import Game
from .player import Player

class Matchmaking():
    
    def __init__(self):
        self.waitingPlayer = None
        self.currentGameId = 0
        
    
    async def findGameForPlayer(self, player: Player) -> Game:
        #If there's no player waiting
        if self.waitingPlayer is None:
            #Set this player to waiting
            self.waitingPlayer = player
            return None
        
        
        game = self.createGame()
        game.addPlayer(player)
        game.addPlayer(self.waitingPlayer)
        
        await player.foundGame(game)
        await self.waitingPlayer.foundGame(game)
        
        self.waitingPlayer = None
        return game
    
    async def disconnectPlayer(self, player:Player):
        if player == self.waitingPlayer:
            self.waitingPlayer = None
        
        
    def createGame(self) -> Game:
        self.currentGameId += 1
        return Game(gameId=self.currentGameId)
    
    def reset(self):
        self.waitingPlayer = None
        self.currentGameId = 0
        