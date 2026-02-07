import { useEffect, useState } from "react";
import api, { fmtMad } from "../api";

export default function Clients() {
  const [rows,setRows]=useState([]);
  const [err,setErr]=useState("");
  useEffect(()=>{ api.get("/clients").then(r=>setRows(r.data)).catch(e=>setErr(String(e))); },[]);

  return (
    <>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
        <div style={{fontSize:22,fontWeight:900}}>Clients</div>
        <a className="btn" href="/docs">Ajouter via API</a>
      </div>
      {err && <div style={{color:"#f87171"}}>Erreur: {err}</div>}
      <div className="tableWrap">
        <table>
          <thead><tr><th>Nom complet</th><th>Téléphone</th><th>+ CIN</th><th>Ville</th><th></th></tr></thead>
          <tbody>
            {rows.map(r => (
              <tr key={r.id}>
                <td>{r.full_name}</td>
                <td>{r.phone}</td>
                <td>{r.cin}</td>
                <td>{r.city}</td>
                <td><div className="actions"><button className="btnGhost">Voir</button></div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="small" style={{marginTop:10}}>Données démo Maroc • monnaie: MAD</div>
    </>
  );
}
