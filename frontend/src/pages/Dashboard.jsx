import { useEffect, useState } from "react";
import api from "../api";

export default function Dashboard(){
  const [stats,setStats]=useState(null);
  const [err,setErr]=useState("");
  useEffect(()=>{ api.get("/dashboard").then(r=>setStats(r.data)).catch(e=>setErr(String(e))); },[]);
  return (
    <>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
        <div>
          <div style={{fontSize:22,fontWeight:900}}>Vue d'ensemble</div>
          <div className="small">Données démo auto-générées (Maroc)</div>
        </div>
      </div>
      {err && <div style={{color:"#f87171"}}>Erreur: {err}</div>}
      {!stats ? <div className="small">Chargement…</div> : (
        <div className="grid">
          <Stat title="Véhicules" value={stats.vehicles}/>
          <Stat title="Clients" value={stats.clients}/>
          <Stat title="Contrats" value={stats.contracts}/>
          <Stat title="Liste Noire" value={stats.blacklist}/>
        </div>
      )}
      <div className="small" style={{marginTop:10}}>Les données se créent automatiquement au premier lancement (PostgreSQL).</div>
    </>
  );
}
function Stat({title,value}){
  return (
    <div className="card">
      <div className="cardTitle">{title}</div>
      <div className="cardValue">{value}</div>
    </div>
  );
}
