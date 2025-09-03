import React from 'react';
import {
  Box,
  Container,
  Typography,
  Link,
  Grid,
  IconButton,
  Divider,
} from '@mui/material';
import {
  GitHub,
  LinkedIn,
  Twitter,
  Email,
  School,
} from '@mui/icons-material';

const Footer = () => {
  return (
    <Box
      component="footer"
      sx={{
        bgcolor: 'primary.main',
        color: 'primary.contrastText',
        py: 6,
        mt: 'auto',
      }}
    >
      <Container maxWidth="lg">
        <Grid container spacing={4}>
          <Grid item xs={12} sm={6} md={3}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <School sx={{ mr: 1 }} />
              <Typography variant="h6" fontWeight="bold">
                Career Guidance AI
              </Typography>
            </Box>
            <Typography variant="body2" sx={{ mb: 2 }}>
              Empowering Grade 10 students to make informed decisions about their academic streams and career paths through AI-powered assessments and personalized recommendations.
            </Typography>
            <Box>
              <IconButton color="inherit" aria-label="GitHub">
                <GitHub />
              </IconButton>
              <IconButton color="inherit" aria-label="LinkedIn">
                <LinkedIn />
              </IconButton>
              <IconButton color="inherit" aria-label="Twitter">
                <Twitter />
              </IconButton>
              <IconButton color="inherit" aria-label="Email">
                <Email />
              </IconButton>
            </Box>
          </Grid>

          <Grid item xs={12} sm={6} md={3}>
            <Typography variant="h6" gutterBottom fontWeight="bold">
              Features
            </Typography>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
              <Link color="inherit" href="#" underline="hover">
                Skills Assessment
              </Link>
              <Link color="inherit" href="#" underline="hover">
                AI Recommendations
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Career Chatbot
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Learning Resources
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Progress Tracking
              </Link>
            </Box>
          </Grid>

          <Grid item xs={12} sm={6} md={3}>
            <Typography variant="h6" gutterBottom fontWeight="bold">
              Academic Streams
            </Typography>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
              <Link color="inherit" href="#" underline="hover">
                Science (PCM/PCB)
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Commerce
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Arts & Humanities
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Vocational Training
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Career Options
              </Link>
            </Box>
          </Grid>

          <Grid item xs={12} sm={6} md={3}>
            <Typography variant="h6" gutterBottom fontWeight="bold">
              Support
            </Typography>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
              <Link color="inherit" href="#" underline="hover">
                Help Center
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Contact Us
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Privacy Policy
              </Link>
              <Link color="inherit" href="#" underline="hover">
                Terms of Service
              </Link>
              <Link color="inherit" href="#" underline="hover">
                FAQ
              </Link>
            </Box>
          </Grid>
        </Grid>

        <Divider sx={{ my: 4, bgcolor: 'rgba(255,255,255,0.2)' }} />

        <Box
          sx={{
            display: 'flex',
            flexDirection: { xs: 'column', sm: 'row' },
            justifyContent: 'space-between',
            alignItems: 'center',
            gap: 2,
          }}
        >
          <Typography variant="body2">
            © {new Date().getFullYear()} Career Guidance AI. All rights reserved.
          </Typography>
          <Typography variant="body2">
            Made with ❤️ for students by students
          </Typography>
        </Box>
      </Container>
    </Box>
  );
};

export default Footer;
