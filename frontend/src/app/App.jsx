import './App.css'
import { useEffect, useRef, useState } from 'react'
import GamePage from '../components/game/GamePage'
import MenuPage from '../components/menu/MenuPage'
import LoginPage from '../components/login/LoginPage'

function App() {
  const [playerToken, setPlayerToken] = useState(null)
  const [playerName, setPlayerName] = useState(null)
  const [gameId, setGameId] = useState(null)
  const [playerSign, setPlayerSign] = useState(null)

  const [sessionTerminationReason, setSessionTerminationReason] = useState(null)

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

  const isItalian = () => navigator.language.toLowerCase().startsWith('it')

  const getPageToDisplay = () => {
    if (playerToken == null) {
      return <LoginPage setPlayerToken={setPlayerToken} setPlayerName={setPlayerName} />
    }
    if (gameId == null) {
      if(sessionTerminationReason != null){
        return <>
          The game session was terminated for the following reason: {sessionTerminationReason}
          <button onClick={()=>setSessionTerminationReason(null)}>Ok</button>
        </>
      }
      if (joiningGame) {
        return <>
        {isItalian() ? "In attesa di un altro giocatore..." : "Waiting for another player..."}
        </>
      } else {
        return <MenuPage findGame={findGame} />
      }
    }
    return <GamePage
      gameId={gameId}
      setGameId={setGameId}
      playerToken={playerToken}
      playerSign={playerSign}
      quitGame={quitGame}
      setSessionTerminationReason={setSessionTerminationReason}
    />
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
