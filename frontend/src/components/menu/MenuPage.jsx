import GamesList from "./GamesList"
import { useState } from "react"

export default function MenuPage({joinGame}) {
    const [refresh, setRefresh] = useState(0)
    const [response, setResponse] = useState("")

    const createGame = async () => {
        try {
            const result = await fetch("/api/games", { method: "POST" })
            if (!result.ok) {
                throw new Error(`Request failed: ${result.status}`)
            }
            setRefresh((val) => val + 1)
        } catch (error) {
            setResponse(error instanceof Error ? error.message : "Request failed")
        }
    }

    return <div className="menu-page">
        {response && <p role="alert">{response}</p>}
        <GamesList refresh={refresh} joinGame={joinGame}/>
        <button className="primary-button create-game-button" onClick={createGame}>Create game</button>
    </div>
}