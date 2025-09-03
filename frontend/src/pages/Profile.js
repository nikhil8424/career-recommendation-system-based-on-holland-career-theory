import React from 'react';
import { Box, Typography, Container } from '@mui/material';

const Profile = () => {
  return (
    <Container maxWidth="lg" sx={{ mt: 12 }}>
      <Box sx={{ textAlign: 'center' }}>
        <Typography variant="h4" gutterBottom>
          User Profile
        </Typography>
        <Typography variant="body1">
          User profile settings and information will be displayed here
        </Typography>
      </Box>
    </Container>
  );
};

export default Profile;
