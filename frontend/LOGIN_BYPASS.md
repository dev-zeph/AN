# TEMPORARY LOGIN BYPASS

This project currently has a temporary login bypass for development and testing purposes.

## How to Remove the Login Bypass

When you are ready to restore normal login functionality:

1. Edit `src/App.js`:
   - Remove the mock user creation
   - Uncomment the normal user authentication code
   - Remove the development banner

Specifically, in `App.js`, replace:

```javascript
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
```

With:

```javascript
useEffect(() => {
  // Check if user is already logged in
  const currentUser = authService.getCurrentUser();
  if (currentUser) {
    setUser(currentUser);
  }
  setLoading(false);
}, []);
```

2. Remove the development banner in the return statement.

## Why This Exists

The login bypass was implemented on August 17, 2025, to facilitate faster development and testing without needing to authenticate each time. This is documented in the project's `activity.json` file.

**IMPORTANT:** This bypass must be removed before deploying to production.
