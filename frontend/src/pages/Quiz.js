import React, { useState } from 'react';
import {
  Box,
  Typography,
  Container,
  Card,
  CardContent,
  Button,
  Radio,
  RadioGroup,
  FormControlLabel,
  FormControl,
  LinearProgress,
  Paper,
  Chip,
  Grid,
  Alert,
  Stepper,
  Step,
  StepLabel
} from '@mui/material';
import { motion, AnimatePresence } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import {
  Psychology as PsychologyIcon,
  Work as WorkIcon,
  School as SchoolIcon
} from '@mui/icons-material';

const quizQuestions = [
  {
    id: 1,
    category: 'Interests',
    question: 'Which of the following activities do you find most engaging?',
    options: [
      { value: 'problem_solving', label: 'Solving complex problems and puzzles', weight: { analytical: 3, creative: 1 } },
      { value: 'helping_others', label: 'Helping people and making a difference', weight: { social: 3, realistic: 1 } },
      { value: 'creating_art', label: 'Creating art, music, or written content', weight: { creative: 3, artistic: 2 } },
      { value: 'leading_teams', label: 'Leading teams and managing projects', weight: { enterprising: 3, social: 1 } }
    ]
  },
  {
    id: 2,
    category: 'Work Environment',
    question: 'What type of work environment would you prefer?',
    options: [
      { value: 'office_structured', label: 'Structured office environment with clear procedures', weight: { conventional: 3, realistic: 1 } },
      { value: 'creative_flexible', label: 'Creative, flexible workspace with artistic freedom', weight: { artistic: 3, creative: 2 } },
      { value: 'outdoor_hands_on', label: 'Outdoor or hands-on work environment', weight: { realistic: 3, investigative: 1 } },
      { value: 'collaborative_social', label: 'Collaborative environment working with people', weight: { social: 3, enterprising: 1 } }
    ]
  },
  {
    id: 3,
    category: 'Skills',
    question: 'Which skill set best describes your strengths?',
    options: [
      { value: 'analytical_technical', label: 'Analytical thinking and technical skills', weight: { investigative: 3, analytical: 2 } },
      { value: 'communication_interpersonal', label: 'Communication and interpersonal skills', weight: { social: 3, enterprising: 2 } },
      { value: 'creativity_innovation', label: 'Creativity and innovative thinking', weight: { artistic: 3, creative: 3 } },
      { value: 'organization_detail', label: 'Organization and attention to detail', weight: { conventional: 3, realistic: 1 } }
    ]
  },
  {
    id: 4,
    category: 'Values',
    question: 'What matters most to you in your career?',
    options: [
      { value: 'stability_security', label: 'Job stability and financial security', weight: { conventional: 2, realistic: 2 } },
      { value: 'impact_meaning', label: 'Making a positive impact and finding meaning', weight: { social: 3, investigative: 1 } },
      { value: 'recognition_achievement', label: 'Recognition and personal achievement', weight: { enterprising: 3, artistic: 1 } },
      { value: 'autonomy_creativity', label: 'Autonomy and creative expression', weight: { artistic: 3, creative: 2 } }
    ]
  },
  {
    id: 5,
    category: 'Problem Solving',
    question: 'How do you prefer to approach problems?',
    options: [
      { value: 'research_analysis', label: 'Through research and systematic analysis', weight: { investigative: 3, analytical: 2 } },
      { value: 'collaboration_discussion', label: 'Through collaboration and group discussion', weight: { social: 3, enterprising: 1 } },
      { value: 'creative_brainstorming', label: 'Through creative brainstorming and innovation', weight: { artistic: 3, creative: 3 } },
      { value: 'practical_experience', label: 'Through practical experience and trial', weight: { realistic: 3, conventional: 1 } }
    ]
  },
  {
    id: 6,
    category: 'Learning Style',
    question: 'How do you learn best?',
    options: [
      { value: 'hands_on_practice', label: 'Hands-on practice and experimentation', weight: { realistic: 3, investigative: 1 } },
      { value: 'reading_research', label: 'Reading, research, and independent study', weight: { investigative: 3, analytical: 2 } },
      { value: 'group_interaction', label: 'Group discussions and interactive sessions', weight: { social: 3, enterprising: 1 } },
      { value: 'creative_projects', label: 'Creative projects and artistic expression', weight: { artistic: 3, creative: 2 } }
    ]
  },
  {
    id: 7,
    category: 'Career Goals',
    question: 'What type of career progression interests you most?',
    options: [
      { value: 'expert_specialist', label: 'Becoming a deep expert or specialist in your field', weight: { investigative: 3, realistic: 1 } },
      { value: 'leader_manager', label: 'Moving into leadership and management roles', weight: { enterprising: 3, social: 1 } },
      { value: 'entrepreneur_innovator', label: 'Starting your own business or innovative venture', weight: { enterprising: 2, artistic: 2, creative: 2 } },
      { value: 'service_impact', label: 'Working in service roles that help others', weight: { social: 3, conventional: 1 } }
    ]
  },
  {
    id: 8,
    category: 'Work-Life Balance',
    question: 'What work-life balance arrangement suits you best?',
    options: [
      { value: 'structured_routine', label: 'Structured 9-5 routine with clear boundaries', weight: { conventional: 3, realistic: 1 } },
      { value: 'flexible_remote', label: 'Flexible hours with remote work options', weight: { artistic: 2, creative: 2, investigative: 1 } },
      { value: 'project_based', label: 'Project-based work with varied schedules', weight: { enterprising: 2, artistic: 2 } },
      { value: 'intensive_rewarding', label: 'Intensive work periods with meaningful rewards', weight: { investigative: 2, social: 2 } }
    ]
  }
];

const careerCategories = {
  realistic: {
    name: 'Realistic (Doer)',
    description: 'You enjoy hands-on work and practical applications.',
    careers: ['Engineer', 'Mechanic', 'Pilot', 'Farmer', 'Chef', 'Electrician'],
    color: '#2e7d32'
  },
  investigative: {
    name: 'Investigative (Thinker)',
    description: 'You love research, analysis, and solving complex problems.',
    careers: ['Scientist', 'Researcher', 'Data Analyst', 'Doctor', 'Psychologist', 'Software Developer'],
    color: '#1976d2'
  },
  artistic: {
    name: 'Artistic (Creator)',
    description: 'You thrive in creative and expressive environments.',
    careers: ['Designer', 'Writer', 'Artist', 'Musician', 'Actor', 'Photographer'],
    color: '#7b1fa2'
  },
  social: {
    name: 'Social (Helper)',
    description: 'You enjoy helping others and working with people.',
    careers: ['Teacher', 'Counselor', 'Nurse', 'Social Worker', 'HR Manager', 'Coach'],
    color: '#388e3c'
  },
  enterprising: {
    name: 'Enterprising (Persuader)',
    description: 'You enjoy leading, managing, and influencing others.',
    careers: ['Manager', 'Sales Representative', 'Entrepreneur', 'Lawyer', 'Marketing Director', 'CEO'],
    color: '#f57c00'
  },
  conventional: {
    name: 'Conventional (Organizer)',
    description: 'You prefer structured environments and detailed work.',
    careers: ['Accountant', 'Administrative Assistant', 'Bank Teller', 'Data Entry Clerk', 'Secretary', 'Bookkeeper'],
    color: '#5d4037'
  }
};

const steps = [
  'Personal Interests',
  'Work Preferences',
  'Skills & Values',
  'Results'
];

const Quiz = () => {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showResults, setShowResults] = useState(false);
  const [scores, setScores] = useState({});
  const navigate = useNavigate();

  const handleAnswerSelect = (questionId, answer) => {
    setAnswers(prev => ({
      ...prev,
      [questionId]: answer
    }));
  };

  const calculateScores = () => {
    const categoryScores = {
      realistic: 0,
      investigative: 0,
      artistic: 0,
      social: 0,
      enterprising: 0,
      conventional: 0,
      analytical: 0,
      creative: 0
    };

    Object.values(answers).forEach(answer => {
      Object.entries(answer.weight).forEach(([category, weight]) => {
        categoryScores[category] = (categoryScores[category] || 0) + weight;
      });
    });

    return categoryScores;
  };

  const handleNext = () => {
    if (currentQuestion < quizQuestions.length - 1) {
      setCurrentQuestion(curr => curr + 1);
    } else {
      const finalScores = calculateScores();
      setScores(finalScores);
      setShowResults(true);
    }
  };

  const handlePrevious = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(curr => curr - 1);
    }
  };

  const getTopCategories = () => {
    const hollandTypes = {
      realistic: scores.realistic || 0,
      investigative: scores.investigative || 0,
      artistic: scores.artistic || 0,
      social: scores.social || 0,
      enterprising: scores.enterprising || 0,
      conventional: scores.conventional || 0
    };

    return Object.entries(hollandTypes)
      .sort(([,a], [,b]) => b - a)
      .slice(0, 3)
      .map(([category, score]) => ({ category, score }));
  };

  const progress = ((currentQuestion + 1) / quizQuestions.length) * 100;
  const currentQuestionData = quizQuestions[currentQuestion];
  const currentAnswer = answers[currentQuestionData?.id];

  const getStepFromQuestion = (questionIndex) => {
    if (questionIndex < 2) return 0;
    if (questionIndex < 4) return 1;
    if (questionIndex < 7) return 2;
    return 3;
  };

  if (showResults) {
    const topCategories = getTopCategories();
    
    return (
      <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <Paper elevation={3} sx={{ p: 4, borderRadius: 2 }}>
            <Box sx={{ textAlign: 'center', mb: 4 }}>
              <PsychologyIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
              <Typography variant="h4" gutterBottom color="primary">
                Your Career Assessment Results
              </Typography>
              <Typography variant="h6" color="text.secondary">
                Based on your responses, here are your top career personality types:
              </Typography>
            </Box>

            <Grid container spacing={3}>
              {topCategories.map(({ category, score }, index) => {
                const categoryData = careerCategories[category];
                return (
                  <Grid item xs={12} md={4} key={category}>
                    <motion.div
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: index * 0.2, duration: 0.5 }}
                    >
                      <Card 
                        elevation={2}
                        sx={{ 
                          height: '100%',
                          border: `3px solid ${categoryData.color}`,
                          position: 'relative',
                          overflow: 'visible'
                        }}
                      >
                        {index === 0 && (
                          <Chip
                            label="TOP MATCH"
                            color="primary"
                            sx={{ 
                              position: 'absolute',
                              top: -10,
                              left: '50%',
                              transform: 'translateX(-50%)',
                              fontWeight: 'bold'
                            }}
                          />
                        )}
                        <CardContent sx={{ p: 3 }}>
                          <Box sx={{ textAlign: 'center', mb: 2 }}>
                            <Box 
                              sx={{ 
                                width: 80, 
                                height: 80, 
                                borderRadius: '50%', 
                                backgroundColor: categoryData.color,
                                display: 'flex',
                                alignItems: 'center',
                                justifyContent: 'center',
                                margin: '0 auto 16px',
                                color: 'white',
                                fontSize: '2rem',
                                fontWeight: 'bold'
                              }}
                            >
                              #{index + 1}
                            </Box>
                            <Typography variant="h6" gutterBottom sx={{ color: categoryData.color, fontWeight: 'bold' }}>
                              {categoryData.name}
                            </Typography>
                            <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                              {categoryData.description}
                            </Typography>
                          </Box>
                          
                          <LinearProgress 
                            variant="determinate" 
                            value={(score / Math.max(...topCategories.map(c => c.score))) * 100}
                            sx={{ 
                              mb: 2, 
                              height: 8, 
                              borderRadius: 4,
                              backgroundColor: 'grey.200',
                              '& .MuiLinearProgress-bar': {
                                backgroundColor: categoryData.color
                              }
                            }}
                          />
                          
                          <Typography variant="body2" gutterBottom fontWeight="bold">
                            Suggested Careers:
                          </Typography>
                          <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                            {categoryData.careers.slice(0, 4).map((career) => (
                              <Chip 
                                key={career} 
                                label={career} 
                                size="small" 
                                sx={{ 
                                  backgroundColor: `${categoryData.color}20`,
                                  color: categoryData.color,
                                  fontWeight: 'medium'
                                }}
                              />
                            ))}
                          </Box>
                        </CardContent>
                      </Card>
                    </motion.div>
                  </Grid>
                );
              })}
            </Grid>

            <Box sx={{ mt: 4, textAlign: 'center' }}>
              <Alert severity="info" sx={{ mb: 3, textAlign: 'left' }}>
                <Typography variant="body2">
                  <strong>Remember:</strong> These results are a starting point for exploration. 
                  Your interests and preferences may evolve, and many careers combine elements from multiple categories.
                </Typography>
              </Alert>
              
              <Box sx={{ display: 'flex', gap: 2, justifyContent: 'center', flexWrap: 'wrap' }}>
                <Button 
                  variant="contained" 
                  onClick={() => navigate('/resources')}
                  startIcon={<SchoolIcon />}
                  size="large"
                >
                  Explore Resources
                </Button>
                <Button 
                  variant="outlined" 
                  onClick={() => {
                    setCurrentQuestion(0);
                    setAnswers({});
                    setShowResults(false);
                    setScores({});
                  }}
                  size="large"
                >
                  Retake Quiz
                </Button>
                <Button 
                  variant="outlined" 
                  onClick={() => navigate('/dashboard')}
                  size="large"
                >
                  Back to Dashboard
                </Button>
              </Box>
            </Box>
          </Paper>
        </motion.div>
      </Container>
    );
  }

  return (
    <Container maxWidth="md" sx={{ mt: 4, mb: 4 }}>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.5 }}
      >
        <Paper elevation={3} sx={{ borderRadius: 2, overflow: 'hidden' }}>
          {/* Header */}
          <Box sx={{ background: 'linear-gradient(135deg, #1976d2 0%, #42a5f5 100%)', color: 'white', p: 3 }}>
            <Typography variant="h4" gutterBottom sx={{ fontWeight: 600 }}>
              Career Assessment Quiz
            </Typography>
            <Typography variant="body1" sx={{ opacity: 0.9 }}>
              Discover your career personality type and explore matching professions
            </Typography>
            
            {/* Progress */}
            <Box sx={{ mt: 3 }}>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                <Typography variant="body2">
                  Question {currentQuestion + 1} of {quizQuestions.length}
                </Typography>
                <Typography variant="body2">
                  {Math.round(progress)}% Complete
                </Typography>
              </Box>
              <LinearProgress 
                variant="determinate" 
                value={progress}
                sx={{ 
                  height: 8, 
                  borderRadius: 4,
                  backgroundColor: 'rgba(255,255,255,0.3)',
                  '& .MuiLinearProgress-bar': {
                    backgroundColor: 'white'
                  }
                }}
              />
            </Box>
          </Box>

          {/* Stepper */}
          <Box sx={{ p: 2, borderBottom: '1px solid', borderColor: 'divider' }}>
            <Stepper activeStep={getStepFromQuestion(currentQuestion)} alternativeLabel>
              {steps.map((label) => (
                <Step key={label}>
                  <StepLabel>{label}</StepLabel>
                </Step>
              ))}
            </Stepper>
          </Box>

          {/* Question */}
          <Box sx={{ p: 4 }}>
            <AnimatePresence mode="wait">
              <motion.div
                key={currentQuestion}
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                exit={{ opacity: 0, x: -20 }}
                transition={{ duration: 0.3 }}
              >
                <Box sx={{ mb: 3 }}>
                  <Chip 
                    label={currentQuestionData.category}
                    color="primary"
                    icon={<WorkIcon />}
                    sx={{ mb: 2 }}
                  />
                  <Typography variant="h6" gutterBottom sx={{ lineHeight: 1.4 }}>
                    {currentQuestionData.question}
                  </Typography>
                </Box>

                <FormControl component="fieldset" sx={{ width: '100%' }}>
                  <RadioGroup
                    value={currentAnswer?.value || ''}
                    onChange={(e) => {
                      const selectedOption = currentQuestionData.options.find(opt => opt.value === e.target.value);
                      if (selectedOption) {
                        handleAnswerSelect(currentQuestionData.id, selectedOption);
                      }
                    }}
                  >
                    {currentQuestionData.options.map((option, index) => (
                      <motion.div
                        key={option.value}
                        initial={{ opacity: 0, y: 10 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: index * 0.1, duration: 0.3 }}
                      >
                        <FormControlLabel
                          value={option.value}
                          control={<Radio />}
                          label={
                            <Typography variant="body1" sx={{ py: 1 }}>
                              {option.label}
                            </Typography>
                          }
                          sx={{
                            width: '100%',
                            margin: 1,
                            padding: 2,
                            borderRadius: 2,
                            border: '1px solid',
                            borderColor: currentAnswer?.value === option.value ? 'primary.main' : 'divider',
                            backgroundColor: currentAnswer?.value === option.value ? 'primary.50' : 'transparent',
                            transition: 'all 0.2s ease',
                            '&:hover': {
                              backgroundColor: 'primary.50',
                              borderColor: 'primary.main'
                            }
                          }}
                        />
                      </motion.div>
                    ))}
                  </RadioGroup>
                </FormControl>
              </motion.div>
            </AnimatePresence>
          </Box>

          {/* Navigation */}
          <Box sx={{ p: 3, borderTop: '1px solid', borderColor: 'divider', display: 'flex', justifyContent: 'space-between' }}>
            <Button
              onClick={handlePrevious}
              disabled={currentQuestion === 0}
              variant="outlined"
              size="large"
            >
              Previous
            </Button>
            
            <Button
              onClick={handleNext}
              disabled={!currentAnswer}
              variant="contained"
              size="large"
            >
              {currentQuestion === quizQuestions.length - 1 ? 'View Results' : 'Next'}
            </Button>
          </Box>
        </Paper>
      </motion.div>
    </Container>
  );
};

export default Quiz;
