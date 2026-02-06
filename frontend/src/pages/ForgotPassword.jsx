import { useState } from "react";
import { useNavigate } from "react-router-dom";

function ForgotPassword() {
  const [message, setMessage] = useState("");
  const navigate = useNavigate();

  function handleSubmit(e) {
    e.preventDefault();
    setMessage("Password reset link has been sent to your email.");
  }

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h2>Forgot Password</h2>
        <p className="subtitle">
          Enter your registered email to reset your password
        </p>

        <form onSubmit={handleSubmit}>
          <input type="email" placeholder="Email" required />
          <button type="submit">Send Reset Link</button>
        </form>

        {message && <p className="success-text">{message}</p>}

        <p className="link-text">
          Back to{" "}
          <span onClick={() => navigate("/")}>Login</span>
        </p>
      </div>
    </div>
  );
}

export default ForgotPassword;
