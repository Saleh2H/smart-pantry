import { NavLink, useNavigate } from "react-router-dom";

function Navbar({ isLoggedIn, onLogout }) {
  const navigate = useNavigate();

  function handleLogout() {
    onLogout();
    navigate("/login");
  }

  return (
    <header className="site-header">
      <div className="brand">اسمارت پنتری</div>
      <nav className="nav-links" aria-label="ناوبری اصلی">
        <NavLink to="/">خانه</NavLink>
        {isLoggedIn ? (
          <>
            <NavLink to="/dashboard">داشبورد</NavLink>
            <NavLink to="/pantry">انبار</NavLink>
            <NavLink to="/recipes">دستور غذاها</NavLink>
            <NavLink to="/matches">پیشنهاد غذا</NavLink>
            <button className="nav-button" type="button" onClick={handleLogout}>
              خروج
            </button>
          </>
        ) : (
          <>
            <NavLink to="/register">ثبت‌نام</NavLink>
            <NavLink to="/login">ورود</NavLink>
          </>
        )}
      </nav>
    </header>
  );
}

export default Navbar;
