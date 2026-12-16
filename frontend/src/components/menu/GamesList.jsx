import { useEffect, useRef, useState } from "react"
import GameJoinButton from "./GameJoinButton"

export default function GamesList({ joinGame }) {
    const [games, setGames] = useState([])
    const wsRef = useRef(null)

    useEffect(() => {
        const socket = new WebSocket("/api/games/list/ws")
        wsRef.current = socket

        socket.onmessage = (event) => {
            setGames(JSON.parse(event.data))
        }

        return () => socket.close()
    }, [])

    return <div className="games-list">
        {games.map((gameId) => <GameJoinButton key={`card-${gameId}`} gameId={gameId} joinGame={joinGame} />)}
    </div>
}