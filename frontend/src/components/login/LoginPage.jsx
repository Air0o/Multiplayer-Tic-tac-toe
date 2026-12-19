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