import { useEffect, useRef, useState } from "react"
import GameJoinButton from "./GameJoinButton"

export default function GamesList({joinGame, refresh}){
    const [response, setResponse] = useState("")
    const [games, setGames] = useState([])

    useEffect(()=>{

        const getGames = async () => {
            try {
                const result = await fetch("/api/games")
                if (!result.ok) {
                    throw new Error(`Request failed: ${result.status}`)
                }

                setGames(await result.json())
            } catch (error) {
                setResponse(error instanceof Error ? error.message : "Request failed")
            }
        }

        getGames()
        
        let interval = window.setInterval(()=>{
            getGames()
        }, 1000)

        return () => window.clearInterval(interval)

    }, [refresh])

    return <div className="games-list">
        {games.map((gameId)=> <GameJoinButton key={`card-${gameId}`} gameId={gameId} joinGame={joinGame}/>)}
    </div>
}