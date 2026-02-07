import { useEffect, useState } from "react";
import api, { fmtMad } from "../api";

export default function Blacklist() {
  const [rows,setRows]=useState([]);
  const [err,setErr]=useState("");
  useEffect(()=>{ api.get("/blacklist").then(r=>setRows(r.data)).catch(e=>setErr(String(e))); },[]);

  return (
    <>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
        <div style={{fontSize:22,fontWeight:900}}>Liste Noire</div>
        <a className="btn" href="/docs">Ajouter via API</a>
      </div>
      {err && <div style={{color:"#f87171"}}>Erreur: {err}</div>}
      <div className="tableWrap">
        <table>
          <thead><tr><th>Nom</th><th>CIN</th><th>Raison</th><th></th></tr></thead>
          <tbody>
            {rows.map(r => (
              <tr key={r.id}>
                <td>{r.full_name}</td>
                <td>{r.cin}</td>
                <td>{r.reason}</td>
                <td><div className="actions"><button className="btnGhost">Retirer</button></div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="small" style={{marginTop:10}}>Données démo Maroc • monnaie: MAD</div>
    </>
  );
}
