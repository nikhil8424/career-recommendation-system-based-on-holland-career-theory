import React from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box,
  Container,
  Typography,
  Button,
  Grid,
  Card,
  CardContent,
  CardMedia,
  Paper,
  Avatar,
  useTheme,
} from '@mui/material';
import {
  Psychology,
  Quiz,
  Chat,
  MenuBook,
  TrendingUp,
  School,
  EmojiObjects,
  Groups,
  Engineering,
  Business,
  Palette,
  Build,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useAuth } from '../context/AuthContext';

const MotionBox = motion(Box);
const MotionCard = motion(Card);

const Home = () => {
  const navigate = useNavigate();
  const theme = useTheme();
  const { isAuthenticated } = useAuth();

  const features = [
    {
      icon: <Psychology />,
      title: 'AI-Powered Assessment',
      description: 'Take a comprehensive quiz that analyzes your skills, interests, and personality traits using advanced AI algorithms.',
    },
    {
      icon: <TrendingUp />,
      title: 'Personalized Recommendations',
      description: 'Get tailored academic stream and career suggestions based on your unique profile and assessment results.',
    },
    {
      icon: <Chat />,
      title: 'Career Guidance Chatbot',
      description: 'Ask questions about careers, streams, and requirements anytime with our intelligent chatbot assistant.',
    },
    {
      icon: <MenuBook />,
      title: 'Learning Resources',
      description: 'Access curated courses, tutorials, and materials to develop skills in your recommended areas.',
    },
  ];

  const streams = [
    {
      icon: <Engineering />,
      title: 'Science Stream',
      description: 'PCM/PCB - Engineering, Medicine, Research, Technology',
      color: '#2196F3',
    },
    {
      icon: <Business />,
      title: 'Commerce Stream',
      description: 'Business, Finance, Accounting, Entrepreneurship',
      color: '#4CAF50',
    },
    {
      icon: <Palette />,
      title: 'Arts & Humanities',
      description: 'Literature, History, Psychology, Design, Media',
      color: '#FF9800',
    },
    {
      icon: <Build />,
      title: 'Vocational Training',
      description: 'Technical trades, Practical skills, Industry-ready careers',
      color: '#9C27B0',
    },
  ];

  const stats = [
    { number: '5000+', label: 'Students Guided' },
    { number: '50+', label: 'Career Options' },
    { number: '95%', label: 'Accuracy Rate' },
    { number: '4.8/5', label: 'User Rating' },
  ];

  return (
    <Box sx={{ pt: 8 }}>
      {/* Hero Section */}
      <Box
        sx={{
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          color: 'white',
          py: 12,
          position: 'relative',
          overflow: 'hidden',
        }}
      >
        <Container maxWidth="lg">
          <Grid container spacing={4} alignItems="center">
            <Grid item xs={12} md={6}>
              <MotionBox
                initial={{ opacity: 0, x: -50 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8 }}
              >
                <Typography
                  variant="h1"
                  sx={{
                    fontSize: { xs: '2.5rem', md: '3.5rem' },
                    fontWeight: 'bold',
                    mb: 3,
                    lineHeight: 1.2,
                  }}
                >
                  Discover Your Perfect
                  <Box component="span" sx={{ color: '#FFD700' }}>
                    {' '}Career Path
                  </Box>
                </Typography>
                <Typography variant="h5" sx={{ mb: 4, opacity: 0.9, lineHeight: 1.6 }}>
                  AI-powered career guidance platform helping Grade 10 students choose the right academic stream and explore exciting career opportunities.
                </Typography>
                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                  <Button
                    variant="contained"
                    size="large"
                    onClick={() => navigate(isAuthenticated ? '/quiz' : '/register')}
                    sx={{
                      bgcolor: 'white',
                      color: 'primary.main',
                      px: 4,
                      py: 1.5,
                      fontSize: '1.1rem',
                      '&:hover': {
                        bgcolor: '#f5f5f5',
                      },
                    }}
                  >
                    {isAuthenticated ? 'Take Assessment' : 'Get Started Free'}
                  </Button>
                  <Button
                    variant="outlined"
                    size="large"
                    onClick={() => navigate('/login')}
                    sx={{
                      borderColor: 'white',
                      color: 'white',
                      px: 4,
                      py: 1.5,
                      fontSize: '1.1rem',
                      '&:hover': {
                        bgcolor: 'rgba(255,255,255,0.1)',
                        borderColor: 'white',
                      },
                    }}
                  >
                    Learn More
                  </Button>
                </Box>
              </MotionBox>
            </Grid>
            <Grid item xs={12} md={6}>
              <MotionBox
                initial={{ opacity: 0, x: 50 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8, delay: 0.2 }}
                sx={{ textAlign: 'center' }}
              >
                <Box
                  component="img"
                  src="/api/placeholder/500/400"
                  alt="Career Guidance"
                  sx={{
                    width: '100%',
                    maxWidth: 500,
                    height: 'auto',
                    borderRadius: 2,
                    boxShadow: '0 20px 40px rgba(0,0,0,0.2)',
                  }}
                />
              </MotionBox>
            </Grid>
          </Grid>
        </Container>
      </Box>

      {/* Stats Section */}
      <Container maxWidth="lg" sx={{ py: 8 }}>
        <Grid container spacing={4}>
          {stats.map((stat, index) => (
            <Grid item xs={6} md={3} key={index}>
              <MotionBox
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                sx={{ textAlign: 'center' }}
              >
                <Typography variant="h3" color="primary" fontWeight="bold">
                  {stat.number}
                </Typography>
                <Typography variant="h6" color="textSecondary">
                  {stat.label}
                </Typography>
              </MotionBox>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* Features Section */}
      <Box sx={{ bgcolor: 'grey.50', py: 10 }}>
        <Container maxWidth="lg">
          <MotionBox
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            sx={{ textAlign: 'center', mb: 8 }}
          >
            <Typography variant="h2" gutterBottom fontWeight="bold">
              Why Choose Our Platform?
            </Typography>
            <Typography variant="h5" color="textSecondary" sx={{ maxWidth: 600, mx: 'auto' }}>
              Comprehensive tools and AI-powered insights to guide your academic and career journey
            </Typography>
          </MotionBox>

          <Grid container spacing={4}>
            {features.map((feature, index) => (
              <Grid item xs={12} sm={6} md={3} key={index}>
                <MotionCard
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.1 }}
                  whileHover={{ y: -5 }}
                  sx={{
                    height: '100%',
                    textAlign: 'center',
                    p: 3,
                    borderRadius: 3,
                    boxShadow: '0 4px 20px rgba(0,0,0,0.1)',
                  }}
                >
                  <Avatar
                    sx={{
                      bgcolor: 'primary.main',
                      width: 64,
                      height: 64,
                      mb: 2,
                      mx: 'auto',
                    }}
                  >
                    {feature.icon}
                  </Avatar>
                  <Typography variant="h6" gutterBottom fontWeight="bold">
                    {feature.title}
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    {feature.description}
                  </Typography>
                </MotionCard>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* Academic Streams Section */}
      <Container maxWidth="lg" sx={{ py: 10 }}>
        <MotionBox
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          sx={{ textAlign: 'center', mb: 8 }}
        >
          <Typography variant="h2" gutterBottom fontWeight="bold">
            Academic Streams We Cover
          </Typography>
          <Typography variant="h5" color="textSecondary" sx={{ maxWidth: 700, mx: 'auto' }}>
            Explore all major academic paths and discover which one aligns with your interests and strengths
          </Typography>
        </MotionBox>

        <Grid container spacing={4}>
          {streams.map((stream, index) => (
            <Grid item xs={12} sm={6} md={3} key={index}>
              <MotionCard
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                whileHover={{ scale: 1.05 }}
                sx={{
                  height: '100%',
                  textAlign: 'center',
                  p: 3,
                  borderRadius: 3,
                  position: 'relative',
                  overflow: 'hidden',
                  '&:hover': {
                    boxShadow: '0 8px 30px rgba(0,0,0,0.15)',
                  },
                }}
              >
                <Box
                  sx={{
                    position: 'absolute',
                    top: 0,
                    left: 0,
                    right: 0,
                    height: 4,
                    bgcolor: stream.color,
                  }}
                />
                <Avatar
                  sx={{
                    bgcolor: stream.color,
                    width: 64,
                    height: 64,
                    mb: 2,
                    mx: 'auto',
                  }}
                >
                  {stream.icon}
                </Avatar>
                <Typography variant="h6" gutterBottom fontWeight="bold">
                  {stream.title}
                </Typography>
                <Typography variant="body2" color="textSecondary">
                  {stream.description}
                </Typography>
              </MotionCard>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* CTA Section */}
      <Box
        sx={{
          bgcolor: 'primary.main',
          color: 'white',
          py: 8,
          textAlign: 'center',
        }}
      >
        <Container maxWidth="md">
          <MotionBox
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            <Typography variant="h3" gutterBottom fontWeight="bold">
              Ready to Discover Your Future?
            </Typography>
            <Typography variant="h6" sx={{ mb: 4, opacity: 0.9 }}>
              Join thousands of students who have found their perfect career path with our AI-powered guidance platform.
            </Typography>
            <Button
              variant="contained"
              size="large"
              onClick={() => navigate(isAuthenticated ? '/dashboard' : '/register')}
              sx={{
                bgcolor: 'white',
                color: 'primary.main',
                px: 6,
                py: 2,
                fontSize: '1.2rem',
                fontWeight: 'bold',
                '&:hover': {
                  bgcolor: '#f5f5f5',
                },
              }}
            >
              {isAuthenticated ? 'Go to Dashboard' : 'Start Your Journey'}
            </Button>
          </MotionBox>
        </Container>
      </Box>
    </Box>
  );
};

export default Home;
