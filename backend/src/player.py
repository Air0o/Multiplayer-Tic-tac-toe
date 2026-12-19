from fastapi import WebSocket

class Player():
    
    def __init__(self, playerId:str, playerName:str):
        self.playerId = playerId
        self.playerName = playerName
        self.matchMakingWs = None

    def setMatchmakingWs(self, ws: WebSocket):
        self.matchMakingWs = ws
        
    async def foundGame(self, game):
        await self.matchMakingWs.send_json({
            "game_id": game.gameId,
            "player_sign": game.getPlayerSign(self)
        })
        
        await self.matchMakingWs.close()