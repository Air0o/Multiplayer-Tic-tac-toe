import GamesList from "./GamesList"
import { useState } from "react"

export default function MenuPage({joinGame, playerToken, playerName}) {
    const createGame = async () => {
        try {
            const result = await fetch("/api/games", { 
                method: "POST" ,
                headers:{
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    "gameName": `${playerName}'s game`,  //TODO add name input
                    "ownerToken": `${playerToken}`,
                })
            })
            if (!result.ok) {
                throw new Error(`Request failed: ${result.status}`)
            }
        } catch (error) {
            console.log(error instanceof Error ? error.message : "Request failed")
        }
    }

    return <div className="menu-page">
        <GamesList joinGame={joinGame}/>
        <button className="primary-button create-game-button" onClick={createGame}>Create game</button>
    </div>
}