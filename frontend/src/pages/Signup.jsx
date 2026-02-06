import { useState } from "react";
import { useNavigate } from "react-router-dom";

function Signup() {
  const navigate = useNavigate();
  const [error, setError] = useState("");

  function handleSignup(e) {
    e.preventDefault();

    const password = e.target.password.value;

    if (password.length < 8) {
      setError("Password must be at least 8 characters long.");
      return;
    }

    setError("");
    alert("Account created successfully!");
    navigate("/");
  }

  return (
    <div className="auth-card">
      <h2>Create Account</h2>
      <p className="subtitle">Sign up to use Virtual Mouse</p>

      <form onSubmit={handleSignup}>
        <input type="text" placeholder="Full Name" required />
        <input type="email" placeholder="Email" required />
        <input
          type="password"
          name="password"
          placeholder="Password (min 8 characters)"
          required
        />

        {error && <p className="error">{error}</p>}

        <button type="submit">Sign Up</button>
      </form>

      <p>
        Already have an account?{" "}
        <span onClick={() => navigate("/")}>Login</span>
      </p>
    </div>
  );
}

export default Signup;
