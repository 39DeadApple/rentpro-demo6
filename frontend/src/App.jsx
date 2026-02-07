import { BrowserRouter, Routes, Route } from "react-router-dom";
import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";
import Vehicles from "./pages/Vehicles";
import Clients from "./pages/Clients";
import Contracts from "./pages/Contracts";
import Blacklist from "./pages/Blacklist";

export default function App(){
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard/>} />
          <Route path="/vehicles" element={<Vehicles/>} />
          <Route path="/clients" element={<Clients/>} />
          <Route path="/contracts" element={<Contracts/>} />
          <Route path="/blacklist" element={<Blacklist/>} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}
