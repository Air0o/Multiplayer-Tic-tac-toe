import { useState } from "react"

export default function LoginPage({ setPlayerToken, setPlayerName }) {

    const [authError, setAuthError] = useState("")


    const login = async () => {
        try {
            let playerName = document.getElementById("playerName").value
            
            const result = await fetch(`/api/auth/${encodeURIComponent(playerName)}`, { method: "POST" })
            if (!result.ok) {
                if(result.status === 409){
                    data = await result.json()
                    setAuthError(data.detail)
                }
                throw new Error(`Request failed: ${result.status}`)
            }

            setPlayerToken(await result.json())
            setPlayerName(playerName)
        } catch (error) {
            console.log(error instanceof Error ? error.message : "Request failed")
        }
    }


    return <div className="login-page">
        Insert your name:
        <input id="playerName" placeholder="name" />
        <button className="primary-button" onClick={login}>Login</button>
        {authError === "" ? "" : <p className="login-error">{authError}</p>}
    </div>
}