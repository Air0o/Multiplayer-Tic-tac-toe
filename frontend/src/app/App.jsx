import './App.css'
import { useEffect, useRef, useState } from 'react'
import GamePage from '../components/game/GamePage'
import MenuPage from '../components/menu/MenuPage'

function App() {

  const [playerId, setPlayerId] = useState(null)
  const [gameId, setGameId] = useState(null)
  const [response, setResponse] = useState('')
  const playerAuthStarted = useRef(false)

  useEffect(() => {
    if (playerAuthStarted.current) return
    playerAuthStarted.current = true

    const getPlayerId = async () => {
      try {
        const result = await fetch("/api/player/auth")
        if (!result.ok) {
          throw new Error(`Request failed: ${result.status}`)
        }

        setPlayerId(await result.json())
      } catch (error) {
        setResponse(error instanceof Error ? error.message : "Request failed")
      }
    }

    getPlayerId()
  }, [])


  const joinGame = async (gameId) => {
    try {
      const result = await fetch(`/api/games/${gameId}/join`, { method: "POST" })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setGameId(await result.json())
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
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
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  return <>
    {response && <p role="alert">{response}</p>}
    {
      gameId == null ? <MenuPage setPlayerId={setPlayerId} joinGame={joinGame} /> : <GamePage gameId={gameId} quitGame={quitGame} />
    }
    <footer>PlayerId:{playerId}</footer>
  </>
}

export default App
