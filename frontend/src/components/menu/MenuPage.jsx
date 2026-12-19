export default function MenuPage({ findGame }) {
    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    return <div className="menu-page">
        <h1>{isItalian() ? 'Tris' : 'Tic tac toe'}</h1>
        <button className="primary-button create-game-button" onClick={findGame}>
            {isItalian() ? "Trova una partita" : "Find game"}
        </button>
        {isItalian() ? "oppure" : "or"}
        <button className="primary-button create-game-button" onClick={findGame}>
            {isItalian() ? "Gioca con un amico" : "Play with friend"}
        </button>
    </div>
}