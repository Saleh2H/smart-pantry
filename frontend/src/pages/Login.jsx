import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { apiRequest, saveToken } from "../api/client.js";

function Login({ onLogin }) {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [message, setMessage] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  function handleChange(event) {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setIsSubmitting(true);
    setMessage("");

    try {
      const data = await apiRequest("/auth/login", {
        method: "POST",
        body: JSON.stringify(formData),
      });
      saveToken(data.access_token);
      onLogin();
      navigate("/dashboard");
    } catch {
      setMessage("ورود ناموفق بود. ایمیل یا رمز عبور را بررسی کنید.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="page-section narrow-section">
      <h1>ورود</h1>
      <form className="form-card" onSubmit={handleSubmit}>
        <label htmlFor="email">ایمیل</label>
        <input
          id="email"
          name="email"
          type="email"
          value={formData.email}
          onChange={handleChange}
          required
        />

        <label htmlFor="password">رمز عبور</label>
        <input
          id="password"
          name="password"
          type="password"
          value={formData.password}
          onChange={handleChange}
          required
        />

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "در حال ورود..." : "ورود"}
        </button>
      </form>

      {message && <p className="message error">{message}</p>}

      <p className="helper-text">
        حساب ندارید؟ <Link to="/register">ثبت‌نام کنید</Link>
      </p>
    </section>
  );
}

export default Login;
