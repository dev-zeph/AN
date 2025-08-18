import { useState, useEffect } from 'react';
import './App.css';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import { authService } from './services/api';
import { Content } from '@carbon/react';
import '@carbon/styles/css/styles.css';

function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // TEMPORARY: Auto-login with mock user for testing
    const mockUser = {
      id: 1,
      email: 'test@anzeph.com',
      name: 'Test User',
      role: 'admin'
    };
    
    // Uncomment the line below to restore normal login behavior
    // const currentUser = authService.getCurrentUser();
    // if (currentUser) {
    //   setUser(currentUser);
    // }
    
    // TEMPORARY: Set mock user directly
    setUser(mockUser);
    setLoading(false);
  }, []);

  if (loading) {
    return (
      <div className="cds--loading-overlay">
        <div className="cds--loading">
          <svg className="cds--loading__svg" viewBox="0 0 100 100">
            <circle className="cds--loading__background" cx="50%" cy="50%" r="42" />
            <circle className="cds--loading__stroke" cx="50%" cy="50%" r="42" />
          </svg>
        </div>
      </div>
    );
  }

  return (
    <div className="App">
      {/* TEMPORARY: Development mode banner */}
      <div className="dev-banner">
        <p>DEVELOPMENT MODE: <span>Login has been bypassed for testing</span> - Remove this before production deployment</p>
      </div>
      
      <Content>
        {user ? (
          <Dashboard user={user} setUser={setUser} />
        ) : (
          <Login setUser={setUser} />
        )}
      </Content>
    </div>
  );
}

export default App;
