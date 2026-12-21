import { useEffect, useState, useRef } from 'react'
import Board from "./Board"

export default function GamePage({ gameId, setGameId, playerToken, playerName, playerSign, quitGame, setSessionTerminationReason }) {
  const [currentPlayer, setCurrentPlayer] = useState('')
  const [board, setBoard] = useState([
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
  ])
  const [response, setResponse] = useState("")
  const [finished, setFinished] = useState(false)
  const [tied, setTied] = useState(false)
  const [resetRequests, setResetRequests] = useState({ "reset_request_x": false, "reset_request_o": false })
  const [otherPlayerName, setOtherPlayerName] = useState(null)


  const wsRef = useRef(null)

  useEffect(() => {
    const socket = new WebSocket(`/api/games/${gameId}/ws`)
    wsRef.current = socket

    socket.onmessage = (event) => {
      let data = JSON.parse(event.data)

      if (data.session_terminated) {
        setSessionTerminationReason(data.session_terminated_reason)
        setGameId("")
        return
      }

      setBoard(data.board)
      setCurrentPlayer(data.current_player_sign)
      setFinished(data.finished)
      setTied(data.tie)
      setResetRequests({ "reset_request_x": data.reset_request_x, "reset_request_o": data.reset_request_o })

      let playerNames = data.player_names
      if(playerNames[0] === playerName){
        setOtherPlayerName(playerNames[1])
      } else{
        setOtherPlayerName(playerNames[0])
      }
    }

    return () => socket.close()
  }, [])

  const doMove = async (coords) => {
    if (!isCurrentPlayer()) return;
    if (finished) return;

    try {
      const result = await fetch(`/api/games/${gameId}/move`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          "x": coords[1],
          "y": coords[0],
          "player_token": playerToken
        })
      })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const requestReset = async () => {
    try {
      const result = await fetch(`/api/games/${gameId}`, {
        method: "DELETE",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          "player_token": playerToken
        })
      })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const isCurrentPlayer = () => playerSign === currentPlayer

  const resetRequested = () => resetRequests.reset_request_x || resetRequests.reset_request_o

  const hasRequestedReset = () => {
    switch (playerSign) {
      case "X":
        return resetRequests.reset_request_x
      case "O":
        return resetRequests.reset_request_o
      default:
        break;
    }
  }

  const isItalian = () => navigator.language.toLowerCase().startsWith('it')

  return (
    <div className="game-page">
      <div className="game-header">
        <div className="player-chip">
          <span className="chip-dot own"></span>
          <span>{isItalian() ? "Tu" : "You"} <strong>{playerSign}</strong></span>
        </div>
        <div className="game-versus">VS</div>
        <div className="player-chip">
          <span className="chip-dot opponent"></span>
          <span>{otherPlayerName || (isItalian() ? "Avversario" : "Opponent")}</span>
        </div>
      </div>

      <p className={`player-turn ${finished ? "finished" : ""}`}>
        {
          finished ? (tied ? (isItalian() ? "Pareggio!" : "It's a draw!") : (isCurrentPlayer() ? (isItalian() ? "Hai vinto!" : "You won!") : (isItalian() ? "Hai perso!" : "You lost!"))) :
            (isCurrentPlayer() ? (isItalian() ? "É il tuo turno" : "Your turn") : (isItalian() ? "Aspetta che l'altro giocatore faccia una mossa..." : `Wait for the other player to make a move...`))
        }
      </p>

      <Board board={board} doMove={doMove} isCurrentPlayer={isCurrentPlayer} finished={finished}/>
      
      <div className="game-actions">
        <button className={`reset-button${hasRequestedReset() ? " pressed" : ""}`} onClick={requestReset}>
          {finished ? (isItalian() ? "Gioca ancora" : "Play again") : (isItalian() ? "Rincomincia" : "Restart")}
          {resetRequested() ? " 1/2" : ""}
        </button>

        <button className="secondary-button" onClick={quitGame}>
          {isItalian() ? "Esci" : "Quit"}
        </button>
      </div>
    </div>
  )
}