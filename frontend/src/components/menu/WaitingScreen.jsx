import { useEffect, useState } from "react"

export default function WaitingScreen() {
    const [time, setTime] = useState(0)
    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    useEffect(() => {
        const startedAt = Date.now()

        const interval = window.setInterval(() => {
            setTime(Math.floor((Date.now() - startedAt)/1000))
        }, 1000)

        return () => window.clearInterval(interval)
    }, [])

    return <div className="status-card waiting-card" role="status">
        <div className="spinner" aria-hidden="true">
            <span>X</span>
            <span>O</span>
        </div>
        <p className="eyebrow">{isItalian() ? "Stiamo cercando" : "Finding your match"}</p>
        <h1>
            {isItalian() ? "In attesa di un avversario" : "Waiting for an opponent"}  {time}s
        </h1>
    </div>
}