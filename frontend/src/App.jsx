
import { useState } from "react";
import Register from "./pages/Register";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";

function App() {
  const [page, setPage] = useState("login");

  const handleLogin = () => {
    setPage("dashboard");
  };

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    setPage("login");
  };

  return (
    <div>
      {page === "dashboard" ? (
        <Dashboard onLogout={handleLogout} />
      ) : (
        <>
          <div className="flex justify-center gap-4 p-4 bg-white shadow">
            <button
              onClick={() => setPage("login")}
              className="px-5 py-2 bg-blue-600 text-white rounded-lg"
            >
              Login
            </button>

            <button
              onClick={() => setPage("register")}
              className="px-5 py-2 bg-green-600 text-white rounded-lg"
            >
              Register
            </button>
          </div>

          {page === "login" ? (
            <Login onLogin={handleLogin} />
          ) : (
            <Register />
          )}
        </>
      )}
    </div>
  );
}

export default App;
