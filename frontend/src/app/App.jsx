import './App.css'
import { useEffect, useRef, useState } from 'react'
import GamePage from '../components/game/GamePage'
import MenuPage from '../components/menu/MenuPage'
import LoginPage from '../components/login/LoginPage'

function App() {
  const [playerToken, setPlayerToken] = useState(null)
  const [playerName, setPlayerName] = useState(null)
  const [gameId, setGameId] = useState(null)
  const [gameName, setGameName] = useState(null)

  const joinGame = async (gameId) => {
    try {
      const result = await fetch(`/api/games/${gameId}/join`, { method: "POST" })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }
      
      let data = await result.json()
      console.log(data);
      
      setGameId(data.gameId)
      setGameName(data.gameName)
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
        if(playerToken == null){
          return <LoginPage setPlayerToken={setPlayerToken} setPlayerName={setPlayerName}/>
        }
        if(gameId == null){
          return <MenuPage setPlayerToken={setPlayerToken} joinGame={joinGame} playerName={playerName} playerToken={playerToken}/>
        }
        return <GamePage gameId={gameId} gameName={gameName} quitGame={quitGame} />
      }

  return <>
    {
      getPageToDisplay()
    }
    <footer>
      Player token:{playerToken}
      <br/>
      Player name:{playerName}
    </footer>
  </>
}

export default App
