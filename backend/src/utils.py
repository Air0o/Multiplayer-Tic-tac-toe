from .player import Player

def getPlayerNames(players: list[Player]):
    names = []
    for player in players:
        names.append(player.playerName)
    return names