import React, { useState } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  IconButton,
  Menu,
  MenuItem,
  Avatar,
  Box,
  useScrollTrigger,
  Slide,
} from '@mui/material';
import {
  AccountCircle,
  Dashboard,
  Quiz,
  Chat,
  MenuBook,
  School,
} from '@mui/icons-material';
import { useAuth } from '../../context/AuthContext';

function HideOnScroll({ children }) {
  const trigger = useScrollTrigger();
  return (
    <Slide appear={false} direction="down" in={!trigger}>
      {children}
    </Slide>
  );
}

const Navbar = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { user, isAuthenticated, logout } = useAuth();
  const [anchorEl, setAnchorEl] = useState(null);

  const handleMenu = (event) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    logout();
    handleClose();
    navigate('/');
  };

  const navItems = [
    { label: 'Dashboard', path: '/dashboard', icon: <Dashboard /> },
    { label: 'Take Quiz', path: '/quiz', icon: <Quiz /> },
    { label: 'AI Chat', path: '/chatbot', icon: <Chat /> },
    { label: 'Resources', path: '/resources', icon: <MenuBook /> },
  ];

  return (
    <HideOnScroll>
      <AppBar position="fixed" elevation={2}>
        <Toolbar>
          <School sx={{ mr: 2 }} />
          <Typography
            variant="h6"
            component="div"
            sx={{ 
              flexGrow: 1, 
              cursor: 'pointer',
              fontWeight: 600,
            }}
            onClick={() => navigate('/')}
          >
            Career Guidance AI
          </Typography>

          {isAuthenticated ? (
            <>
              <Box sx={{ display: { xs: 'none', sm: 'flex' }, mr: 2 }}>
                {navItems.map((item) => (
                  <Button
                    key={item.path}
                    color={location.pathname === item.path ? 'secondary' : 'inherit'}
                    onClick={() => navigate(item.path)}
                    startIcon={item.icon}
                    sx={{ mx: 0.5 }}
                  >
                    {item.label}
                  </Button>
                ))}
              </Box>

              <IconButton
                size="large"
                aria-label="account of current user"
                aria-controls="menu-appbar"
                aria-haspopup="true"
                onClick={handleMenu}
                color="inherit"
              >
                <Avatar sx={{ width: 32, height: 32 }}>
                  {user?.full_name?.charAt(0) || <AccountCircle />}
                </Avatar>
              </IconButton>
              <Menu
                id="menu-appbar"
                anchorEl={anchorEl}
                anchorOrigin={{
                  vertical: 'bottom',
                  horizontal: 'right',
                }}
                keepMounted
                transformOrigin={{
                  vertical: 'top',
                  horizontal: 'right',
                }}
                open={Boolean(anchorEl)}
                onClose={handleClose}
              >
                <MenuItem onClick={() => { navigate('/profile'); handleClose(); }}>
                  Profile
                </MenuItem>
                <MenuItem onClick={() => { navigate('/dashboard'); handleClose(); }}>
                  Dashboard
                </MenuItem>
                <MenuItem onClick={handleLogout}>
                  Logout
                </MenuItem>
              </Menu>
            </>
          ) : (
            <Box sx={{ display: 'flex', gap: 1 }}>
              <Button
                color="inherit"
                onClick={() => navigate('/login')}
                variant={location.pathname === '/login' ? 'outlined' : 'text'}
              >
                Login
              </Button>
              <Button
                color="secondary"
                onClick={() => navigate('/register')}
                variant={location.pathname === '/register' ? 'contained' : 'outlined'}
              >
                Register
              </Button>
            </Box>
          )}
        </Toolbar>
      </AppBar>
    </HideOnScroll>
  );
};

export default Navbar;
