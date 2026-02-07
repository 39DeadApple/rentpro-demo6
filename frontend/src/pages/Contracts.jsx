import { useEffect, useState } from "react";
import api, { fmtMad } from "../api";

export default function Contracts() {
  const [rows,setRows]=useState([]);
  const [err,setErr]=useState("");
  useEffect(()=>{ api.get("/contracts").then(r=>setRows(r.data)).catch(e=>setErr(String(e))); },[]);

  return (
    <>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
        <div style={{fontSize:22,fontWeight:900}}>Contrats</div>
        <a className="btn" href="/docs">Ajouter via API</a>
      </div>
      {err && <div style={{color:"#f87171"}}>Erreur: {err}</div>}
      <div className="tableWrap">
        <table>
          <thead><tr><th>Client ID</th><th>Véhicule ID</th><th>Début</th><th>Fin</th><th>Tarif/jour</th><th>Total</th><th>Statut</th><th></th></tr></thead>
          <tbody>
            {rows.map(r => (
              <tr key={r.id}>
                <td>{r.client_id}</td>
                <td>{r.vehicle_id}</td>
                <td>{r.start_date}</td>
                <td>{r.end_date}</td>
                <td>{fmtMad(r.daily_rate_mad)}</td>
                <td>{fmtMad(r.total_mad)}</td>
                <td>{r.status}</td>
                <td><div className="actions"><button className="btnGhost">PDF</button></div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="small" style={{marginTop:10}}>Données démo Maroc • monnaie: MAD</div>
    </>
  );
}
