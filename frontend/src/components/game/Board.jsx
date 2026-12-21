import Cell from "./Cell";

export default function Board({ board, doMove, isCurrentPlayer, finished }) {

    const buildBoard = () => {
        let components = [];

        for (let i = 0; i < 3; i++) {
            for (let j = 0; j < 3; j++) {
                let cell = <Cell
                    key={i*3 + j}
                    value={board[i][j]}
                    coords={[i, j]}
                    onClick={doMove}
                    isCurrentPlayer={isCurrentPlayer}
                    finished={finished}
                    />

                components.push(cell);
            }
            components.push(<br key={`break-${i}`}/>)
        }
        return components;
    }


    return (
        <div className="board">
            {buildBoard()}
        </div>
    );
}