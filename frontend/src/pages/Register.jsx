import { useState } from "react";
import { Link } from "react-router-dom";

import { apiRequest } from "../api/client.js";

function Register() {
  const [formData, setFormData] = useState({
    username: "",
    email: "",
    password: "",
  });
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);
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
      await apiRequest("/auth/register", {
        method: "POST",
        body: JSON.stringify(formData),
      });
      setIsError(false);
      setMessage("ثبت‌نام با موفقیت انجام شد. حالا می‌توانید وارد شوید.");
      setFormData({ username: "", email: "", password: "" });
    } catch {
      setIsError(true);
      setMessage("ثبت‌نام ناموفق بود. ایمیل یا نام کاربری ممکن است تکراری باشد.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="page-section narrow-section">
      <h1>ثبت‌نام</h1>
      <form className="form-card" onSubmit={handleSubmit}>
        <label htmlFor="username">نام کاربری</label>
        <input
          id="username"
          name="username"
          type="text"
          value={formData.username}
          onChange={handleChange}
          required
        />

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
          {isSubmitting ? "در حال ثبت‌نام..." : "ثبت‌نام"}
        </button>
      </form>

      {message && <p className={isError ? "message error" : "message success"}>{message}</p>}

      <p className="helper-text">
        حساب دارید؟ <Link to="/login">وارد شوید</Link>
      </p>
    </section>
  );
}

export default Register;
