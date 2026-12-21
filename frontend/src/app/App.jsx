import './App.css'
import { useEffect, useRef, useState } from 'react'
import GamePage from '../components/game/GamePage'
import MenuPage from '../components/menu/MenuPage'
import LoginPage from '../components/login/LoginPage'
import WaitingScreen from '../components/menu/WaitingScreen'
import SessionTerminatedScreen from '../components/menu/SessionTerminatedScreen'

function App() {
  const [playerToken, setPlayerToken] = useState("")
  const [playerName, setPlayerName] = useState("")
  const [playerSign, setPlayerSign] = useState("")
  const [gameId, setGameId] = useState("")

  const [sessionTerminationReason, setSessionTerminationReason] = useState("")

  const [joiningGame, setJoiningGame] = useState(false)
  const matchmakingWsRef = useRef(false)

  const findGame = async () => {
    setJoiningGame(true)

    const socket = new WebSocket(`/api/games/find?player_token=${playerToken}`)
    matchmakingWsRef.current = socket

    socket.onmessage = (event) => {
      let data = JSON.parse(event.data)

      setGameId(data.game_id)
      setPlayerSign(data.player_sign)

      setJoiningGame(false)
    }
  }

  const quitGame = async () => {
    if (gameId === "") return;

    try {
      const result = await fetch(`/api/games/${gameId}/leave`, { method: "POST" })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setGameId("")
    } catch (error) {
      console.log(error instanceof Error ? error.message : "Request failed")
    }
  }

  const getPageToDisplay = () => {
    if (playerToken === "") {
      return <LoginPage setPlayerToken={setPlayerToken} setPlayerName={setPlayerName} />
    }
    if (gameId === "") {
      if(sessionTerminationReason != ""){
        return <SessionTerminatedScreen sessionTerminatedReason={sessionTerminationReason} setSessionTerminatedReason={setSessionTerminationReason}/>
      }
      if (joiningGame) {
        return <WaitingScreen/>
      } else {
        return <MenuPage findGame={findGame} />
      }
    }
    return <GamePage
      gameId={gameId}
      setGameId={setGameId}
      playerToken={playerToken}
      playerName={playerName}
      playerSign={playerSign}
      quitGame={quitGame}
      setSessionTerminationReason={setSessionTerminationReason}
    />
  }

  return (
    <main className="app-shell">
      <div className="ambient-shape ambient-shape-one" aria-hidden="true">×</div>
      <div className="ambient-shape ambient-shape-two" aria-hidden="true">○</div>
      {getPageToDisplay()}
    </main>
  )
}

export default App
