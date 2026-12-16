export default function GameJoinButton({gameId, gameName, joinGame}){
    return <div className="game-card">
        <span className="game-name" title={gameId}>{gameName}</span>
        <span className="game-id" title={gameId}>Id: {gameId}</span>
        <button className="primary-button game-button" onClick={() => joinGame(gameId)}>
            Join
        </button>
    </div>
}