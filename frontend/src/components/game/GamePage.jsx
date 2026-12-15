import { useEffect, useState, useRef } from 'react'
import Board from "./Board"

export default function GamePage({ gameId, quitGame }) {
  const [player, setPlayer] = useState('')
  const [board, setBoard] = useState([
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
  ])
  const [response, setResponse] = useState('')
  const [finished, setFinished] = useState(false)

  const getBoard = async () => {
    try {
      const result = await fetch(`/api/games/${gameId}/board`)
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setBoard(await result.json())
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const getPlayer = async () => {
    try {
      const result = await fetch(`/api/games/${gameId}/turn`)
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setPlayer(await result.json())
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const getFinished = async () => {
    try {
      const result = await fetch(`/api/games/${gameId}/finished`)
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setFinished(await result.json())
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const fetchAllData = () => {
    getBoard();
    getPlayer();
    getFinished();
  }

  useEffect(() => {
    fetchAllData()

    let interval = window.setInterval(() => {
      fetchAllData()
    }, 1000)

    return () => window.clearInterval(interval)
  }, [gameId])

  const doMove = async (coords) => {

    try {
      const result = await fetch(`/api/games/${gameId}/move`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          x: coords[1],
          y: coords[0]
        })
      })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      fetchAllData()
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  const reset = async () => {
    try {
      const result = await fetch(`/api/games/${gameId}`, {
        method: "DELETE"
      })
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      getBoard()
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }
  
  return (
    <div className="game-page">
      <p className="player-status">Player: {player}</p>
      {finished && <p className="winner-status" aria-live="polite">{player} won!</p>}
      <Board board={board} doMove={doMove} />
      <div className="game-actions">
        <button className="primary-button" onClick={reset}>{finished ? "Play again" : "Restart"}</button>
        <button className="secondary-button" onClick={quitGame}>Quit</button>
      </div>
    </div>
  )
}