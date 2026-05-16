import { useState } from "react";
import { Navigate, Route, Routes } from "react-router-dom";

import Navbar from "./components/Navbar.jsx";
import ProtectedRoute from "./components/ProtectedRoute.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import Home from "./pages/Home.jsx";
import Login from "./pages/Login.jsx";
import Matches from "./pages/Matches.jsx";
import Pantry from "./pages/Pantry.jsx";
import Recipes from "./pages/Recipes.jsx";
import Register from "./pages/Register.jsx";
import { clearToken, getToken } from "./api/client.js";

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(Boolean(getToken()));

  function handleLogin() {
    setIsLoggedIn(true);
  }

  function handleLogout() {
    clearToken();
    setIsLoggedIn(false);
  }

  return (
    <div className="app-shell">
      <Navbar isLoggedIn={isLoggedIn} onLogout={handleLogout} />
      <main className="page-container">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/register" element={<Register />} />
          <Route path="/login" element={<Login onLogin={handleLogin} />} />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute isLoggedIn={isLoggedIn}>
                <Dashboard />
              </ProtectedRoute>
            }
          />
          <Route
            path="/pantry"
            element={
              <ProtectedRoute isLoggedIn={isLoggedIn}>
                <Pantry />
              </ProtectedRoute>
            }
          />
          <Route
            path="/recipes"
            element={
              <ProtectedRoute isLoggedIn={isLoggedIn}>
                <Recipes />
              </ProtectedRoute>
            }
          />
          <Route
            path="/matches"
            element={
              <ProtectedRoute isLoggedIn={isLoggedIn}>
                <Matches />
              </ProtectedRoute>
            }
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
