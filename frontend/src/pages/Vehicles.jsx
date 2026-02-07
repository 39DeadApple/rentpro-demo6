import { useEffect, useState } from "react";
import api, { fmtMad } from "../api";

export default function Vehicles() {
  const [rows,setRows]=useState([]);
  const [err,setErr]=useState("");
  useEffect(()=>{ api.get("/vehicles").then(r=>setRows(r.data)).catch(e=>setErr(String(e))); },[]);

  return (
    <>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
        <div style={{fontSize:22,fontWeight:900}}>Véhicules</div>
        <a className="btn" href="/docs">Ajouter via API</a>
      </div>
      {err && <div style={{color:"#f87171"}}>Erreur: {err}</div>}
      <div className="tableWrap">
        <table>
          <thead><tr><th>Marque</th><th>Modèle</th><th>Plaque</th><th>Ville</th><th>Tarif/jour</th><th>Caution</th><th>Statut</th><th></th></tr></thead>
          <tbody>
            {rows.map(r => (
              <tr key={r.id}>
                <td>{r.brand}</td>
                <td>{r.model}</td>
                <td>{r.plate}</td>
                <td>{r.city}</td>
                <td>{fmtMad(r.daily_rate_mad)}</td>
                <td>{fmtMad(r.deposit_mad)}</td>
                <td>{r.status}</td>
                <td><div className="actions"><button className="btnGhost">Modifier</button></div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="small" style={{marginTop:10}}>Données démo Maroc • monnaie: MAD</div>
    </>
  );
}
