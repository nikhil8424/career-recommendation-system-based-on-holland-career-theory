import React from 'react';
import { Box, Typography, Container, Grid, Card, CardContent, Button } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { Quiz, Chat, MenuBook, TrendingUp } from '@mui/icons-material';

const Dashboard = () => {
  const navigate = useNavigate();

  const quickActions = [
    {
      title: 'Take Assessment',
      description: 'Start your career guidance quiz',
      icon: <Quiz />,
      action: () => navigate('/quiz'),
      color: '#2196F3'
    },
    {
      title: 'AI Chat',
      description: 'Get instant career advice',
      icon: <Chat />,
      action: () => navigate('/chatbot'),
      color: '#4CAF50'
    },
    {
      title: 'Learning Resources',
      description: 'Explore courses and materials',
      icon: <MenuBook />,
      action: () => navigate('/resources'),
      color: '#FF9800'
    },
    {
      title: 'View Results',
      description: 'Check your past assessments',
      icon: <TrendingUp />,
      action: () => navigate('/results'),
      color: '#9C27B0'
    }
  ];

  return (
    <Container maxWidth="lg" sx={{ mt: 12, mb: 4 }}>
      <Box sx={{ mb: 4 }}>
        <Typography variant="h3" gutterBottom fontWeight="bold">
          Welcome to Your Dashboard
        </Typography>
        <Typography variant="h6" color="textSecondary">
          Your personalized career guidance center
        </Typography>
      </Box>

      <Grid container spacing={3}>
        {quickActions.map((action, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <Card
              sx={{
                height: '100%',
                cursor: 'pointer',
                transition: 'all 0.3s',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  boxShadow: 3
                }
              }}
              onClick={action.action}
            >
              <CardContent sx={{ textAlign: 'center', p: 3 }}>
                <Box
                  sx={{
                    display: 'inline-flex',
                    p: 2,
                    borderRadius: 2,
                    bgcolor: `${action.color}20`,
                    color: action.color,
                    mb: 2
                  }}
                >
                  {action.icon}
                </Box>
                <Typography variant="h6" gutterBottom fontWeight="bold">
                  {action.title}
                </Typography>
                <Typography variant="body2" color="textSecondary">
                  {action.description}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Container>
  );
};

export default Dashboard;
