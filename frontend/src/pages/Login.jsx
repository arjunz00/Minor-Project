import { useNavigate } from "react-router-dom";
import { useState } from "react";

function Login() {
  const navigate = useNavigate();
  const [error, setError] = useState("");
  const [remember, setRemember] = useState(false);

  function handleLogin(e) {
    e.preventDefault();
    const password = e.target.password.value;

    if (password.length < 8) {
      setError("Password must be at least 8 characters long.");
      return;
    }

    // 🔐 Remember Me logic
    if (remember) {
      localStorage.setItem("isLoggedIn", "true");
    } else {
      sessionStorage.setItem("isLoggedIn", "true");
    }

    navigate("/dashboard");
  }

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1 className="app-title">Virtual Mouse Controller</h1>
        <p className="subtitle">Control your system using hand gestures</p>

        <h2>Login</h2>

        <form onSubmit={handleLogin}>
          <input type="email" placeholder="Email" required />
          <input
            type="password"
            name="password"
            placeholder="Password (min 8 characters)"
            required
          />
          <p className="forgot-text" onClick={() => navigate("/forgot-password")}>
             Forgot Password?
</p>


          {/* Remember Me */}
          <div className="remember-box">
            <input
              type="checkbox"
              id="remember"
              onChange={(e) => setRemember(e.target.checked)}
            />
            <label htmlFor="remember">Remember Me</label>
          </div>

          {error && <p className="error-text">{error}</p>}

          <button type="submit">Login</button>
        </form>

        <p className="link-text">
          New user? <span onClick={() => navigate("/signup")}>Sign Up</span>
        </p>
      </div>
    </div>
  );
}

export default Login;
