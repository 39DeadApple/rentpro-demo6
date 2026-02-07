import { NavLink } from "react-router-dom";
const linkClass = ({isActive}) => (isActive ? "active" : "");
export default function Sidebar(){
  return (
    <aside className="sidebar">
      <div className="brand">RentPro</div>
      <div className="small">SaaS Location de voitures (Maroc)</div>
      <nav className="nav">
        <NavLink className={linkClass} to="/">Tableau de bord</NavLink>
        <NavLink className={linkClass} to="/vehicles">Véhicules</NavLink>
        <NavLink className={linkClass} to="/clients">Clients</NavLink>
        <NavLink className={linkClass} to="/contracts">Contrats</NavLink>
        <NavLink className={linkClass} to="/blacklist"><span>Liste Noire</span><span className="badge">!</span></NavLink>
      </nav>
    </aside>
  );
}
