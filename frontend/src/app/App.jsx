import './App.css'
import { useEffect, useState } from 'react'
import Board from '../components/Board'

function App() {
  const [player, setPlayer] = useState('')
  const [board, setBoard] = useState([
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
  ])
  const [response, setResponse] = useState('')

  const getBoard = async () => {
    try {
      const result = await fetch("/api/board")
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
      const result = await fetch("/api/player")
      if (!result.ok) {
        throw new Error(`Request failed: ${result.status}`)
      }

      setPlayer(await result.json())
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  useEffect(() => {
    getBoard()
    getPlayer()

    window.setInterval(()=>{getBoard(); getPlayer()}, 1000)
  }, [])

  const doMove = async (coords) => {
    
    try {
      const result = await fetch("/api/board/move", {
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

      getBoard()
    } catch (error) {
      setResponse(error instanceof Error ? error.message : "Request failed")
    }
  }

  return (
    <>
    Player: {player}
    {response && <p role="alert">{response}</p>}

    <Board board={board} doMove={doMove}/>
    </>
  )
}

export default App
