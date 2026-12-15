export default function Cell({value, coords, onClick}){
    return (
        <button onClick={() => onClick(coords)} className="cell">
            {value}
        </button>
    );
}