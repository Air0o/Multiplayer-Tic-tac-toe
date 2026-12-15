export default function GameJoinButton({gameId, joinGame}){
    return <button className="primary-button game-button" onClick={() => joinGame(gameId)}>Join game {gameId}</button>
}