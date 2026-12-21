import { useState, useRef } from "react"

export default function LoginPage({ setPlayerToken, setPlayerName }) {

    const authWsRef = useRef(false)
    const [authError, setAuthError] = useState("")


    const login = async () => {
        let playerName = document.getElementById("playerName").value
        
        const socket = new WebSocket(`/api/auth/${encodeURIComponent(playerName)}`)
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
        <h1>{isItalian() ? 'Tris' : 'Tic tac toe'}</h1>
        {isItalian() ? "Inserisci il tuo nome:" : "Insert your name:"}
        <input id="playerName" placeholder="..." onKeyDown={(event) => event.key == "Enter" ? login() : ""}/>
        <button className="primary-button" onClick={login}>
            {isItalian() ? "Gioca" : "Play"}
        </button>
        {authError === "" ? "" : <p className="login-error">{authError}</p>}
    </div>
}