export default function SessionTerminatedScreen({ sessionTerminatedReason, setSessionTerminatedReason }) {
    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    return <div className="status-card">
        <p className="eyebrow">{isItalian() ? "Sessione terminata" : "Session complete"}</p>
        <h1>{isItalian() ? "Partita conclusa" : "Match ended"}</h1>
        <p className="status-detail">{sessionTerminatedReason}</p>
        <button className="primary-button" onClick={() => setSessionTerminatedReason("")}>
            {isItalian() ? "Torna al menu" : "Back to menu"}
        </button>
    </div>
}