import axios from "axios";
const api = axios.create({ baseURL: "" });
export default api;
export const fmtMad = (n) => new Intl.NumberFormat("fr-MA").format(Number(n)) + " MAD";
