import React, { useState } from 'react';
import axios from 'axios';
import {
  TextInput,
  Button,
  Form,
  Stack,
  Grid,
  Column,
  InlineNotification
} from '@carbon/react';
import { Scale } from '@carbon/icons-react';

const Login = ({ setUser }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    
    try {
      const response = await axios.post('http://localhost:8000/auth/login', { email, password });
      
      if (response.data.access_token) {
        localStorage.setItem('token', response.data.access_token);
        localStorage.setItem('user', JSON.stringify(response.data.user));
        setUser(response.data.user);
      }
    } catch (err) {
      setError('Invalid email or password');
      console.error('Login error:', err);
    }
  };

  return (
    <Grid className="login-page" fullWidth>
      <Column lg={4} md={4} sm={4} className="login-container">
        <Stack gap={7}>
          <div className="login-header">
            <div className="login-logo">
              <Scale size={32} />
            </div>
            <h1>AN. Zeph and Associates</h1>
            <h4>Legal Document Search System</h4>
          </div>
          
          {error && (
            <InlineNotification
              kind="error"
              title="Error:"
              subtitle={error}
              hideCloseButton
            />
          )}
          
          <Form onSubmit={handleLogin}>
            <Stack gap={7}>
              <TextInput
                id="email"
                labelText="Email"
                placeholder="Enter your email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
              
              <TextInput
                id="password"
                labelText="Password"
                type="password"
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
              
              <Button type="submit" kind="primary" size="md" className="login-button">
                Login
              </Button>
              
              <p className="forgot-password">
                <a href="/forgot-password">Forgot Password?</a>
              </p>
            </Stack>
          </Form>
        </Stack>
      </Column>
    </Grid>
  );
};

export default Login;
