export default function Cell({value, coords, onClick, isCurrentPlayer, finished}){
    const isAvailable = !finished && isCurrentPlayer() && String(value).trim() === ""

    return (
        <button
            type="button"
            onClick={() => onClick(coords)}
            disabled={!isAvailable}
            className={`cell ${isAvailable ? "active" : "inactive"}`}
            aria-label={isAvailable ? "Available cell" : "Unavailable cell"}>
            {value}
        </button>
    );
}