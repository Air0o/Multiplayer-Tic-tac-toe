export default function MenuPage({ findGame }) {
    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    return <div className="menu-page">
        <div className="brand-mark small" aria-hidden="true">
            <span>X</span>
            <span>O</span>
        </div>
        <div className="screen-heading">
            <p className="eyebrow">{isItalian() ? "Sei pronto?" : "Ready to play?"}</p>
            <h1>{isItalian() ? 'Scegli la sfida' : 'Choose a match'}</h1>
        </div>
        <button className="primary-button create-game-button" onClick={findGame}>
            {isItalian() ? "Trova un avversario" : "Find an opponent"}
        </button>
        <span className="or-divider"><span>{isItalian() ? "oppure" : "or"}</span></span>
        <button className="primary-button create-game-button" onClick={findGame}>
            {isItalian() ? "Gioca con un amico" : "Play with friend"}
        </button>
    </div>
}