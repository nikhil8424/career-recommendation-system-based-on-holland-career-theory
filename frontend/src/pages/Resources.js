import React, { useState } from 'react';
import {
  Box,
  Typography,
  Container,
  Paper,
  Card,
  CardContent,
  CardMedia,
  Grid,
  Chip,
  Button,
  TextField,
  InputAdornment,
  Tab,
  Tabs,
  Rating,
  Avatar,
  Divider,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Alert,
  Link
} from '@mui/material';
import {
  Search as SearchIcon,
  Code as CodeIcon,
  Business as BusinessIcon,
  Psychology as PsychologyIcon,
  Engineering as EngineeringIcon,
  School as SchoolIcon,
  Computer as ComputerIcon,
  TrendingUp as TrendingUpIcon,
  Language as LanguageIcon,
  Security as SecurityIcon,
  Cloud as CloudIcon,
  Analytics as AnalyticsIcon,
  DesignServices as DesignIcon,
  Campaign as MarketingIcon,
  Launch as LaunchIcon,
  Star as StarIcon,
  AccessTime as TimeIcon,
  Group as GroupIcon,
  Certificate as CertificateIcon,
  OpenInNew as OpenInNewIcon
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const resourceCategories = [
  { id: 'all', label: 'All Resources', icon: <SchoolIcon /> },
  { id: 'programming', label: 'Programming', icon: <CodeIcon /> },
  { id: 'data-science', label: 'Data Science', icon: <AnalyticsIcon /> },
  { id: 'design', label: 'Design', icon: <DesignIcon /> },
  { id: 'business', label: 'Business', icon: <BusinessIcon /> },
  { id: 'cybersecurity', label: 'Cybersecurity', icon: <SecurityIcon /> },
  { id: 'cloud', label: 'Cloud Computing', icon: <CloudIcon /> },
  { id: 'marketing', label: 'Digital Marketing', icon: <MarketingIcon /> }
];

const learningResources = [
  // Programming
  {
    id: 1,
    title: "Complete Python Bootcamp: From Zero to Hero",
    provider: "Tech Academy",
    category: "programming",
    type: "Course",
    difficulty: "Beginner",
    duration: "12 weeks",
    rating: 4.8,
    students: "125,000+",
    price: "$89",
    originalPrice: "$199",
    image: "/api/placeholder/300/200",
    description: "Master Python programming from basics to advanced concepts including web development, data analysis, and automation.",
    skills: ["Python", "Web Development", "Data Analysis", "Automation"],
    includes: ["40+ hours of video", "Coding exercises", "Certificate of completion", "Lifetime access"],
    link: "https://example.com/python-bootcamp"
  },
  {
    id: 2,
    title: "Full Stack JavaScript Development",
    provider: "CodeMasters",
    category: "programming",
    type: "Course",
    difficulty: "Intermediate",
    duration: "16 weeks",
    rating: 4.7,
    students: "89,000+",
    price: "$149",
    originalPrice: "$299",
    image: "/api/placeholder/300/200",
    description: "Build modern web applications using React, Node.js, MongoDB, and Express. Portfolio projects included.",
    skills: ["JavaScript", "React", "Node.js", "MongoDB", "Express"],
    includes: ["50+ hours of video", "5 portfolio projects", "Career support", "1-on-1 mentoring"],
    link: "https://example.com/fullstack-js"
  },
  // Data Science
  {
    id: 3,
    title: "Data Science and Machine Learning Masterclass",
    provider: "DataPro Institute",
    category: "data-science",
    type: "Course",
    difficulty: "Intermediate",
    duration: "20 weeks",
    rating: 4.9,
    students: "67,000+",
    price: "$199",
    originalPrice: "$399",
    image: "/api/placeholder/300/200",
    description: "Comprehensive data science program covering statistics, machine learning, and real-world projects.",
    skills: ["Python", "Machine Learning", "Statistics", "Pandas", "Scikit-learn", "TensorFlow"],
    includes: ["60+ hours of video", "10 real projects", "Industry certificate", "Job placement assistance"],
    link: "https://example.com/data-science-masterclass"
  },
  {
    id: 4,
    title: "SQL for Data Analysis",
    provider: "QueryMaster",
    category: "data-science",
    type: "Course",
    difficulty: "Beginner",
    duration: "8 weeks",
    rating: 4.6,
    students: "145,000+",
    price: "$69",
    originalPrice: "$149",
    image: "/api/placeholder/300/200",
    description: "Master SQL for data analysis with hands-on practice using real business datasets.",
    skills: ["SQL", "Database Management", "Data Analysis", "Business Intelligence"],
    includes: ["25+ hours of video", "Practice databases", "SQL cheat sheets", "Certificate"],
    link: "https://example.com/sql-data-analysis"
  },
  // Design
  {
    id: 5,
    title: "UX/UI Design Complete Course",
    provider: "Design Institute",
    category: "design",
    type: "Course",
    difficulty: "Beginner",
    duration: "14 weeks",
    rating: 4.8,
    students: "78,000+",
    price: "$129",
    originalPrice: "$259",
    image: "/api/placeholder/300/200",
    description: "Learn user experience and user interface design with industry-standard tools and methodologies.",
    skills: ["Figma", "Adobe XD", "User Research", "Prototyping", "Design Systems"],
    includes: ["35+ hours of video", "Design projects", "Template library", "Industry certificate"],
    link: "https://example.com/ux-ui-design"
  },
  {
    id: 6,
    title: "Graphic Design Fundamentals",
    provider: "Creative Studio",
    category: "design",
    type: "Course",
    difficulty: "Beginner",
    duration: "10 weeks",
    rating: 4.5,
    students: "92,000+",
    price: "$99",
    originalPrice: "$199",
    image: "/api/placeholder/300/200",
    description: "Master graphic design principles using Adobe Creative Suite and create stunning visual content.",
    skills: ["Photoshop", "Illustrator", "InDesign", "Typography", "Color Theory"],
    includes: ["30+ hours of video", "Design templates", "Adobe software basics", "Portfolio guidance"],
    link: "https://example.com/graphic-design"
  },
  // Business
  {
    id: 7,
    title: "Digital Marketing Strategy & Analytics",
    provider: "Marketing Pro",
    category: "marketing",
    type: "Course",
    difficulty: "Intermediate",
    duration: "12 weeks",
    rating: 4.7,
    students: "56,000+",
    price: "$159",
    originalPrice: "$319",
    image: "/api/placeholder/300/200",
    description: "Comprehensive digital marketing course covering SEO, PPC, social media, and analytics.",
    skills: ["SEO", "Google Ads", "Facebook Ads", "Google Analytics", "Content Marketing"],
    includes: ["40+ hours of video", "Marketing templates", "Live campaigns", "Google certifications"],
    link: "https://example.com/digital-marketing"
  },
  {
    id: 8,
    title: "Project Management Professional (PMP)",
    provider: "PM Institute",
    category: "business",
    type: "Certification",
    difficulty: "Advanced",
    duration: "16 weeks",
    rating: 4.9,
    students: "34,000+",
    price: "$299",
    originalPrice: "$599",
    image: "/api/placeholder/300/200",
    description: "Prepare for PMP certification with comprehensive project management training and exam prep.",
    skills: ["Project Management", "Agile", "Scrum", "Risk Management", "Leadership"],
    includes: ["60+ hours of video", "PMP exam prep", "Practice tests", "Study materials"],
    link: "https://example.com/pmp-certification"
  },
  // Cybersecurity
  {
    id: 9,
    title: "Ethical Hacking and Penetration Testing",
    provider: "CyberSec Academy",
    category: "cybersecurity",
    type: "Course",
    difficulty: "Advanced",
    duration: "18 weeks",
    rating: 4.8,
    students: "23,000+",
    price: "$249",
    originalPrice: "$499",
    image: "/api/placeholder/300/200",
    description: "Learn ethical hacking techniques and penetration testing methodologies for cybersecurity.",
    skills: ["Ethical Hacking", "Penetration Testing", "Network Security", "Kali Linux", "Security Assessment"],
    includes: ["45+ hours of video", "Virtual labs", "Security tools", "CEH preparation"],
    link: "https://example.com/ethical-hacking"
  },
  // Cloud Computing
  {
    id: 10,
    title: "AWS Solutions Architect Associate",
    provider: "CloudMasters",
    category: "cloud",
    type: "Certification",
    difficulty: "Intermediate",
    duration: "14 weeks",
    rating: 4.9,
    students: "45,000+",
    price: "$179",
    originalPrice: "$359",
    image: "/api/placeholder/300/200",
    description: "Master AWS cloud services and prepare for the Solutions Architect Associate certification.",
    skills: ["AWS", "Cloud Architecture", "EC2", "S3", "VPC", "Lambda"],
    includes: ["50+ hours of video", "Hands-on labs", "Practice exams", "Real-world projects"],
    link: "https://example.com/aws-solutions-architect"
  }
];

const trendingSkills = [
  { name: "Artificial Intelligence", growth: "+45%", icon: <PsychologyIcon /> },
  { name: "Cloud Computing", growth: "+38%", icon: <CloudIcon /> },
  { name: "Cybersecurity", growth: "+35%", icon: <SecurityIcon /> },
  { name: "Data Science", growth: "+32%", icon: <AnalyticsIcon /> },
  { name: "UX/UI Design", growth: "+28%", icon: <DesignIcon /> },
  { name: "Digital Marketing", growth: "+25%", icon: <MarketingIcon /> }
];

const Resources = () => {
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [searchTerm, setSearchTerm] = useState('');
  const [tabValue, setTabValue] = useState(0);

  const filteredResources = learningResources.filter(resource => {
    const matchesCategory = selectedCategory === 'all' || resource.category === selectedCategory;
    const matchesSearch = resource.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         resource.skills.some(skill => skill.toLowerCase().includes(searchTerm.toLowerCase())) ||
                         resource.provider.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  const getDifficultyColor = (difficulty) => {
    switch (difficulty.toLowerCase()) {
      case 'beginner': return 'success';
      case 'intermediate': return 'warning';
      case 'advanced': return 'error';
      default: return 'default';
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        {/* Header */}
        <Box sx={{ textAlign: 'center', mb: 4 }}>
          <Typography variant="h3" gutterBottom sx={{ fontWeight: 600, color: 'primary.main' }}>
            Learning Resources Hub
          </Typography>
          <Typography variant="h6" color="text.secondary" sx={{ mb: 3 }}>
            Curated courses and certifications to advance your career
          </Typography>
          
          {/* Search */}
          <TextField
            fullWidth
            placeholder="Search courses, skills, or providers..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            InputProps={{
              startAdornment: (
                <InputAdornment position="start">
                  <SearchIcon />
                </InputAdornment>
              ),
            }}
            sx={{ maxWidth: 600, mx: 'auto' }}
          />
        </Box>

        {/* Tabs */}
        <Paper elevation={2} sx={{ mb: 4 }}>
          <Tabs
            value={tabValue}
            onChange={(e, newValue) => setTabValue(newValue)}
            variant="fullWidth"
            sx={{ borderBottom: '1px solid', borderColor: 'divider' }}
          >
            <Tab label="All Courses" />
            <Tab label="Trending Skills" />
            <Tab label="Free Resources" />
          </Tabs>
        </Paper>

        {tabValue === 0 && (
          <>
            {/* Category Filters */}
            <Box sx={{ mb: 4 }}>
              <Typography variant="h6" gutterBottom sx={{ mb: 2 }}>
                Filter by Category
              </Typography>
              <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                {resourceCategories.map((category) => (
                  <Chip
                    key={category.id}
                    icon={category.icon}
                    label={category.label}
                    onClick={() => setSelectedCategory(category.id)}
                    color={selectedCategory === category.id ? 'primary' : 'default'}
                    variant={selectedCategory === category.id ? 'filled' : 'outlined'}
                    sx={{ cursor: 'pointer' }}
                  />
                ))}
              </Box>
            </Box>

            {/* Resources Grid */}
            <Grid container spacing={3}>
              {filteredResources.map((resource, index) => (
                <Grid item xs={12} md={6} lg={4} key={resource.id}>
                  <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: index * 0.1, duration: 0.3 }}
                  >
                    <Card 
                      elevation={2}
                      sx={{ 
                        height: '100%',
                        display: 'flex',
                        flexDirection: 'column',
                        transition: 'all 0.3s ease',
                        '&:hover': {
                          transform: 'translateY(-4px)',
                          boxShadow: 6
                        }
                      }}
                    >
                      <CardMedia
                        component="div"
                        sx={{ 
                          height: 200, 
                          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                          display: 'flex',
                          alignItems: 'center',
                          justifyContent: 'center',
                          color: 'white',
                          fontSize: '3rem'
                        }}
                      >
                        {resourceCategories.find(cat => cat.id === resource.category)?.icon}
                      </CardMedia>
                      
                      <CardContent sx={{ flex: 1, p: 3 }}>
                        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 2 }}>
                          <Typography variant="h6" gutterBottom sx={{ fontWeight: 600, lineHeight: 1.3 }}>
                            {resource.title}
                          </Typography>
                          {resource.originalPrice && (
                            <Chip label="Sale" color="error" size="small" />
                          )}
                        </Box>
                        
                        <Typography variant="body2" color="primary" gutterBottom sx={{ fontWeight: 500 }}>
                          {resource.provider}
                        </Typography>
                        
                        <Typography variant="body2" color="text.secondary" sx={{ mb: 2, lineHeight: 1.4 }}>
                          {resource.description}
                        </Typography>
                        
                        {/* Rating and Stats */}
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 2 }}>
                          <Rating value={resource.rating} readOnly size="small" />
                          <Typography variant="body2" color="text.secondary">
                            {resource.rating} ({resource.students} students)
                          </Typography>
                        </Box>
                        
                        {/* Difficulty and Duration */}
                        <Box sx={{ display: 'flex', gap: 1, mb: 2 }}>
                          <Chip 
                            label={resource.difficulty}
                            color={getDifficultyColor(resource.difficulty)}
                            size="small"
                          />
                          <Chip 
                            label={resource.duration}
                            variant="outlined"
                            size="small"
                            icon={<TimeIcon />}
                          />
                        </Box>
                        
                        {/* Skills */}
                        <Box sx={{ mb: 2 }}>
                          <Typography variant="body2" gutterBottom sx={{ fontWeight: 500 }}>
                            Skills you'll learn:
                          </Typography>
                          <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                            {resource.skills.slice(0, 4).map((skill) => (
                              <Chip 
                                key={skill} 
                                label={skill} 
                                size="small" 
                                variant="outlined"
                                sx={{ fontSize: '0.7rem', height: 24 }}
                              />
                            ))}
                            {resource.skills.length > 4 && (
                              <Chip 
                                label={`+${resource.skills.length - 4} more`}
                                size="small" 
                                variant="outlined"
                                sx={{ fontSize: '0.7rem', height: 24 }}
                              />
                            )}
                          </Box>
                        </Box>
                        
                        {/* What's Included */}
                        <Box sx={{ mb: 3 }}>
                          <Typography variant="body2" gutterBottom sx={{ fontWeight: 500 }}>
                            What's included:
                          </Typography>
                          <List dense sx={{ py: 0 }}>
                            {resource.includes.slice(0, 2).map((item, idx) => (
                              <ListItem key={idx} sx={{ py: 0, px: 0 }}>
                                <ListItemIcon sx={{ minWidth: 20 }}>
                                  <StarIcon fontSize="small" color="primary" />
                                </ListItemIcon>
                                <ListItemText 
                                  primary={item} 
                                  primaryTypographyProps={{ variant: 'body2', fontSize: '0.8rem' }}
                                />
                              </ListItem>
                            ))}
                          </List>
                        </Box>
                        
                        {/* Price and Action */}
                        <Box sx={{ mt: 'auto' }}>
                          <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 2 }}>
                            <Box>
                              <Typography variant="h6" color="primary" sx={{ fontWeight: 'bold' }}>
                                {resource.price}
                              </Typography>
                              {resource.originalPrice && (
                                <Typography 
                                  variant="body2" 
                                  color="text.secondary" 
                                  sx={{ textDecoration: 'line-through' }}
                                >
                                  {resource.originalPrice}
                                </Typography>
                              )}
                            </Box>
                            <Button 
                              variant="contained" 
                              endIcon={<OpenInNewIcon />}
                              component={Link}
                              href={resource.link}
                              target="_blank"
                              sx={{ 
                                background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                                '&:hover': {
                                  background: 'linear-gradient(135deg, #5a67d8 0%, #6b46c1 100%)'
                                }
                              }}
                            >
                              Enroll Now
                            </Button>
                          </Box>
                        </Box>
                      </CardContent>
                    </Card>
                  </motion.div>
                </Grid>
              ))}
            </Grid>
          </>
        )}

        {tabValue === 1 && (
          <Box>
            <Typography variant="h5" gutterBottom sx={{ mb: 3, fontWeight: 600 }}>
              Trending Skills in 2024
            </Typography>
            <Grid container spacing={3}>
              {trendingSkills.map((skill, index) => (
                <Grid item xs={12} sm={6} md={4} key={skill.name}>
                  <motion.div
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1, duration: 0.3 }}
                  >
                    <Card elevation={2} sx={{ p: 3, textAlign: 'center', height: '100%' }}>
                      <Box sx={{ mb: 2 }}>
                        {React.cloneElement(skill.icon, { 
                          sx: { fontSize: 48, color: 'primary.main' } 
                        })}
                      </Box>
                      <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
                        {skill.name}
                      </Typography>
                      <Chip 
                        label={`${skill.growth} growth`}
                        color="success" 
                        icon={<TrendingUpIcon />}
                        sx={{ fontWeight: 'bold' }}
                      />
                    </Card>
                  </motion.div>
                </Grid>
              ))}
            </Grid>
          </Box>
        )}

        {tabValue === 2 && (
          <Box>
            <Typography variant="h5" gutterBottom sx={{ mb: 3, fontWeight: 600 }}>
              Free Learning Resources
            </Typography>
            <Alert severity="info" sx={{ mb: 3 }}>
              <Typography variant="body1">
                Here are some excellent free resources to get you started on your learning journey:
              </Typography>
            </Alert>
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <Card elevation={2}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom color="primary">
                      🎓 Free Online Courses
                    </Typography>
                    <List>
                      <ListItem>
                        <ListItemText 
                          primary="Codecademy - Free coding lessons"
                          secondary="Interactive programming tutorials"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="Khan Academy - Computer Science"
                          secondary="Comprehensive CS fundamentals"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="freeCodeCamp - Full-stack development"
                          secondary="Complete web development curriculum"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="Coursera - Audit courses for free"
                          secondary="University-level courses from top institutions"
                        />
                      </ListItem>
                    </List>
                  </CardContent>
                </Card>
              </Grid>
              <Grid item xs={12} md={6}>
                <Card elevation={2}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom color="primary">
                      📚 Practice Platforms
                    </Typography>
                    <List>
                      <ListItem>
                        <ListItemText 
                          primary="HackerRank - Coding challenges"
                          secondary="Practice programming skills"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="LeetCode - Algorithm practice"
                          secondary="Prepare for technical interviews"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="GitHub - Open source projects"
                          secondary="Contribute to real-world projects"
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText 
                          primary="Kaggle - Data science competitions"
                          secondary="Practice with real datasets"
                        />
                      </ListItem>
                    </List>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </Box>
        )}

        {/* Call to Action */}
        <Paper 
          elevation={3} 
          sx={{ 
            mt: 6, 
            p: 4, 
            textAlign: 'center',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white'
          }}
        >
          <Typography variant="h5" gutterBottom sx={{ fontWeight: 600 }}>
            Ready to Start Learning?
          </Typography>
          <Typography variant="body1" sx={{ mb: 3 }}>
            Join thousands of professionals who have advanced their careers through continuous learning.
          </Typography>
          <Button 
            variant="contained" 
            size="large" 
            sx={{ 
              bgcolor: 'white', 
              color: 'primary.main',
              '&:hover': {
                bgcolor: 'grey.100'
              }
            }}
            startIcon={<LaunchIcon />}
          >
            Take Our Career Quiz
          </Button>
        </Paper>
      </motion.div>
    </Container>
  );
};

export default Resources;
