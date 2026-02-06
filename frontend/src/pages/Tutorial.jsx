import Sidebar from "../components/Sidebar";

function Tutorial() {
  return (
    <div className="dashboard-layout">
      <Sidebar />

      <div className="tutorial-container">
        <h2>How to Use Virtual Mouse Controller</h2>
        <p className="tutorial-subtitle">
          Follow the steps below to control your system using hand gestures
        </p>

        <div className="tutorial-card">
          <h3>Step 1: Start the Application</h3>
          <p>
            Login to the application and go to the Dashboard.
            Click on the <strong>Start</strong> button to activate the virtual mouse.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 2: Cursor Movement</h3>
          <p>
            Raise your <strong>index finger</strong> and move your hand.
            The cursor will follow the movement of your index finger.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 3: Left Click</h3>
          <p>
            Bring your <strong>thumb and index finger together</strong>
            (pinch gesture) to perform a left click.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 4: Right Click</h3>
          <p>
            Pinch your <strong>index finger and middle finger</strong>
            together to perform a right click.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 5: Scroll</h3>
          <p>
            Use <strong>two fingers</strong> and move them up or down
            to scroll the screen vertically.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 6: Drag and Drop</h3>
          <p>
            Hold the <strong>pinch gesture</strong> (thumb + index finger)
            and move your hand to drag objects.
            Release the pinch to drop.
          </p>
        </div>

        <div className="tutorial-card">
          <h3>Step 7: Stop the Virtual Mouse</h3>
          <p>
            Click the <strong>Stop</strong> button on the dashboard
            to deactivate gesture control safely.
          </p>
        </div>

        <div className="tutorial-card tips">
          <h3>Tips for Best Performance</h3>
          <ul>
            <li>Ensure proper lighting for better hand detection.</li>
            <li>Keep your hand within the camera frame.</li>
            <li>Avoid sudden fast movements.</li>
            <li>Use plain background for higher accuracy.</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default Tutorial;
