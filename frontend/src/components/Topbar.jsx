export default function Topbar(){
  return (
    <div className="topbar">
      <div>
        <div style={{fontWeight:900}}>Tableau de bord</div>
        <div className="small">RentPro Maroc • Données démo (MAD)</div>
      </div>
      <a className="btnGhost" href="/docs">Docs API</a>
    </div>
  );
}
