export default function SessionTerminatedScreen({ sessionTerminatedReason, setSessionTerminatedReason }) {
    const isItalian = () => navigator.language.toLowerCase().startsWith('it')

    return <>
        {
            isItalian() ?
                `La sessione di gioco è stata terminata per il seguente motivo: ${sessionTerminatedReason}` :
                `The game session was terminated for the following reason: ${sessionTerminatedReason}`
        }
        <button onClick={() => setSessionTerminatedReason("")}>Ok</button>
    </>
}