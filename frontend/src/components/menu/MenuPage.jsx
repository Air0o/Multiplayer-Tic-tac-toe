export default function MenuPage({ findGame }) {

    return <div className="menu-page">
        <button className="primary-button create-game-button" onClick={findGame}>Find game</button>
        <button className="primary-button create-game-button" onClick={findGame}>Play with friend</button>
    </div>
}