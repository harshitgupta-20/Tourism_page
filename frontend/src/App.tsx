import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './AuthContext';
import Login from './pages/Login';
import Signup from './pages/Signup';
import Tours from './pages/Tours';
import MyBookings from './pages/MyBookings';
import ProviderTours from './pages/ProviderTours';
import AdminTours from './pages/AdminTours';
import './styles/App.css';

const Navigation: React.FC = () => {
  const { isAuthenticated, role, logout } = useAuth();

  return (
    <nav className="navbar">
      <div className="nav-content">
        <div className="nav-left">
          <h1>Tourism App</h1>
          {isAuthenticated && (
            <div className="nav-links">
              <Link to="/">Tours</Link>
              {role === 'customer' && (
                <Link to="/my-bookings">My Bookings</Link>
              )}
              {role === 'provider' && (
                <Link to="/provider/tours">Manage Tours</Link>
              )}
              {role === 'admin' && (
                <Link to="/admin/tours">Pending Tours</Link>
              )}
            </div>
          )}
        </div>
        <div className="nav-right">
          {isAuthenticated ? (
            <button
              onClick={logout}
              className="btn-logout"
            >
              Logout ({role})
            </button>
          ) : (
            <div className="auth-buttons">
              <Link to="/login">
                <button className="btn-nav btn-login">
                  Login
                </button>
              </Link>
              <Link to="/signup">
                <button className="btn-nav btn-signup">
                  Sign Up
                </button>
              </Link>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

const PrivateRoute: React.FC<{ children: React.ReactNode; allowedRoles?: string[] }> = ({ children, allowedRoles }) => {
  const { isAuthenticated, role } = useAuth();

  if (!isAuthenticated) {
    return <Navigate to="/login" />;
  }

  if (allowedRoles && role && !allowedRoles.includes(role)) {
    return <Navigate to="/" />;
  }

  return <>{children}</>;
};

const AppRoutes: React.FC = () => {
  const { isAuthenticated } = useAuth();

  return (
    <Routes>
      <Route path="/login" element={isAuthenticated ? <Navigate to="/" /> : <Login />} />
      <Route path="/signup" element={isAuthenticated ? <Navigate to="/" /> : <Signup />} />
      <Route path="/" element={<PrivateRoute><Tours /></PrivateRoute>} />
      <Route path="/my-bookings" element={<PrivateRoute allowedRoles={['customer']}><MyBookings /></PrivateRoute>} />
      <Route path="/provider/tours" element={<PrivateRoute allowedRoles={['provider']}><ProviderTours /></PrivateRoute>} />
      <Route path="/admin/tours" element={<PrivateRoute allowedRoles={['admin']}><AdminTours /></PrivateRoute>} />
    </Routes>
  );
};

const App: React.FC = () => {
  return (
    <AuthProvider>
      <Router>
        <div style={{ minHeight: '100vh', backgroundColor: '#f8f9fa' }}>
          <Navigation />
          <AppRoutes />
        </div>
      </Router>
    </AuthProvider>
  );
};

export default App;
