import Sidebar from "../components/Sidebar";
import VideoDemo from "../components/VideoDemo";

function Dashboard() {
  return (
    <div className="dashboard-layout">
      <Sidebar />

      <div className="dashboard-main">
        <h2 className="page-title">Dashboard</h2>

        <div className="dashboard-grid">
          {/* LEFT CARD */}
          <div className="card">
            <h3>Live Demo</h3>

            <VideoDemo />

            <div className="controls">
              <button className="btn start">Start</button>
              <button className="btn stop">Stop</button>
            </div>
          </div>

          {/* RIGHT CARD */}
          <div className="card">
            <h3>Application Features</h3>

            <ul className="feature-list">
              <li>☝ Cursor movement using index finger</li>
              <li>👌 Left & Right click using pinch</li>
              <li>📜 Scroll using two fingers</li>
              <li>📂 Drag and drop support</li>
              <li>🌙 Low-light optimization</li>
              <li>⚙ Custom gesture settings</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
