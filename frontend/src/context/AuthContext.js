import React, { createContext, useContext, useState, useEffect } from 'react';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import axios from 'axios';
import toast from 'react-hot-toast';

const AuthContext = createContext();

// Axios default config
axios.defaults.baseURL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [token, setToken] = useState(() => localStorage.getItem('token'));
  const [user, setUser] = useState(null);
  const queryClient = useQueryClient();

  // Set axios authorization header
  useEffect(() => {
    if (token) {
      axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    } else {
      delete axios.defaults.headers.common['Authorization'];
    }
  }, [token]);

  // Get current user
  const { data: userData, isLoading } = useQuery(
    'currentUser',
    () => axios.get('/api/auth/me').then(res => res.data),
    {
      enabled: !!token,
      onSuccess: (data) => setUser(data),
      onError: () => logout(),
    }
  );

  // Login mutation
  const loginMutation = useMutation(
    (credentials) => {
      const formData = new FormData();
      formData.append('username', credentials.username);
      formData.append('password', credentials.password);
      return axios.post('/api/auth/token', formData);
    },
    {
      onSuccess: (response) => {
        const { access_token } = response.data;
        setToken(access_token);
        localStorage.setItem('token', access_token);
        queryClient.invalidateQueries('currentUser');
        toast.success('Login successful!');
      },
      onError: (error) => {
        toast.error(error.response?.data?.detail || 'Login failed');
      },
    }
  );

  // Register mutation
  const registerMutation = useMutation(
    (userData) => axios.post('/api/auth/register', userData),
    {
      onSuccess: () => {
        toast.success('Registration successful! Please login.');
      },
      onError: (error) => {
        toast.error(error.response?.data?.detail || 'Registration failed');
      },
    }
  );

  const login = (credentials) => {
    return loginMutation.mutate(credentials);
  };

  const register = (userData) => {
    return registerMutation.mutate(userData);
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem('token');
    queryClient.clear();
    toast.success('Logged out successfully');
  };

  const isAuthenticated = !!token && !!user;

  const value = {
    user,
    token,
    isAuthenticated,
    isLoading,
    login,
    register,
    logout,
    isLoginLoading: loginMutation.isLoading,
    isRegisterLoading: registerMutation.isLoading,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};
