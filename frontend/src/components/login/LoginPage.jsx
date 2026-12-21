import { useState, useRef } from "react"

export default function LoginPage({ setPlayerToken, setPlayerName }) {

    const authWsRef = useRef(false)
    const [authError, setAuthError] = useState("")


    const login = async () => {
        let playerName = document.getElementById("playerName").value
        
        const socket = new WebSocket(`/api/auth?player_name=${encodeURIComponent(playerName)}`)
        authWsRef.current = socket

        socket.onmessage = (event) => {
            let data = JSON.parse(event.data)
            setPlayerToken(data.player_token)
            setPlayerName(playerName)
        }

        socket.onerror = (event) => setAuthError(event)

    }

    const isItalian = () => navigator.language.toLowerCase().startsWith('it')


    return <div className="login-page">
        <div className="brand-mark" aria-hidden="true">
            <span>X</span>
            <span>O</span>
        </div>
        <div className="screen-heading">
            <h1>{isItalian() ? 'Tris' : 'Tic Tac Toe'}</h1>
        </div>
        <label className="field-label" htmlFor="playerName">
            {isItalian() ? "Come ti chiami?" : "What should we call you?"}
        </label>
        <input id="playerName" placeholder={isItalian() ? "Il tuo nome" : "Your name"} onKeyDown={(event) => event.key == "Enter" ? login() : ""}/>
        <button className="primary-button" onClick={login}>
            {isItalian() ? "Gioca" : "Play"}
        </button>
        {authError === "" ? "" : <p className="login-error">{authError}</p>}
    </div>
}