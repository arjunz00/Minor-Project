import { useNavigate } from "react-router-dom";

function Sidebar() {
  const navigate = useNavigate();

  return (
    <div className="sidebar">
      <h2 className="logo">🖐 VM</h2>

      <button onClick={() => navigate("/dashboard")}>Dashboard</button>
      <button onClick={() => navigate("/tutorial")}>Tutorial</button>
      <button className="logout" onClick={() => navigate("/")}>
      <button
  className="logout"
  onClick={() => {
    localStorage.removeItem("isLoggedIn");
    sessionStorage.removeItem("isLoggedIn");
    navigate("/");
  }}
>
  Logout
</button>


      </button>
    </div>
  );
}

export default Sidebar;
