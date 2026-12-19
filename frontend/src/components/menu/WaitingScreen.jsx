import { useEffect, useState, useRef } from "react"

export default function WaitingScreen() {
    const [time, setTime] = useState(0)
    const ref = useRef(null)

    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    useEffect(() => {
        const startedAt = Date.now()

        const interval = window.setInterval(() => {
            setTime(Math.floor((Date.now() - startedAt)/1000))
        }, 1000)

        return () => window.clearInterval(interval)
    }, [])

    return <>
        {isItalian() ? "In attesa di un altro giocatore... " : "Waiting for another player... "}
        ({time})
    </>
}