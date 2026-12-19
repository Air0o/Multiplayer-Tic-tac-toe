import './App.css'
import { useEffect, useRef, useState } from 'react'
import GamePage from '../components/game/GamePage'
import MenuPage from '../components/menu/MenuPage'
import LoginPage from '../components/login/LoginPage'

function App() {
  const [playerToken, setPlayerToken] = useState(null)
  const [playerName, setPlayerName] = useState(null)
  const [gameId, setGameId] = useState(null)
  const [waitingForPlayers, setWaitingForPlayers] = useState(false)

  const findGame = async () => {
    try {
      const result = await fetch("/api/games/new/find", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          "playerToken": `${playerToken}`
        })
      })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      let data = await result.json()

      console.log(data);

      if(data.waitingForPlayers){
        setWaitingForPlayers(true)
      }
      setGameId(data.gameId)
    } catch (error) {
      console.log(error instanceof Error ? error.message : "Request failed")
    }
  }
  
  const quitGame = async () => {
    if (gameId == null) return;

    try {
      const result = await fetch(`/api/games/${gameId}/leave`, { method: "POST" })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setGameId(null)
    } catch (error) {
      console.log(error instanceof Error ? error.message : "Request failed")
    }
  }

  const getPageToDisplay = () => {
    if (playerToken == null) {
      return <LoginPage setPlayerToken={setPlayerToken} setPlayerName={setPlayerName} />
    }
    if (gameId == null) {
      if(waitingForPlayers){
        return <>
          Waiting for other players...
        </>
      } else{
        return <MenuPage findGame={findGame} />
      }
    }
    return <GamePage gameId={gameId} quitGame={quitGame} />
  }

  return <>
    {
      getPageToDisplay()
    }
    <footer>
      {playerToken == null ? "" : `Player token: ${playerToken}`}
      <br />
      {playerName == null ? "" : `Player name: ${playerName}`}
    </footer>
  </>
}

export default App
