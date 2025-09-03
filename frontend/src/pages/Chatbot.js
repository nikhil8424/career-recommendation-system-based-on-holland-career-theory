import React, { useState, useRef, useEffect } from 'react';
import {
  Box,
  Typography,
  Container,
  Paper,
  TextField,
  Button,
  Avatar,
  Card,
  CardContent,
  Chip,
  IconButton,
  Alert,
  CircularProgress,
  Grid,
  Divider
} from '@mui/material';
import {
  Send as SendIcon,
  SmartToy as BotIcon,
  Person as PersonIcon,
  Clear as ClearIcon,
  Psychology as PsychologyIcon,
  WorkOutline as WorkIcon,
  School as SchoolIcon,
  TrendingUp as TrendingUpIcon
} from '@mui/icons-material';
import { motion, AnimatePresence } from 'framer-motion';
import axios from 'axios';
import toast from 'react-hot-toast';

const suggestedQuestions = [
  {
    icon: <WorkIcon />,
    text: "What career paths match my skills in technology?",
    category: "Career Exploration"
  },
  {
    icon: <SchoolIcon />,
    text: "What skills should I develop for data science?",
    category: "Skill Development"
  },
  {
    icon: <TrendingUpIcon />,
    text: "What are the trending careers in 2024?",
    category: "Market Trends"
  },
  {
    icon: <PsychologyIcon />,
    text: "How do I transition from engineering to management?",
    category: "Career Change"
  }
];

const Chatbot = () => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your AI Career Advisor. I'm here to help you with career guidance, skill development, and professional growth. How can I assist you today?",
      sender: 'bot',
      timestamp: new Date()
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (messageText = inputMessage.trim()) => {
    if (!messageText || isLoading) return;

    const userMessage = {
      id: Date.now(),
      text: messageText,
      sender: 'user',
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);

    try {
      // Simulate AI response with realistic career advice
      const response = await simulateAIResponse(messageText);
      
      const botMessage = {
        id: Date.now() + 1,
        text: response,
        sender: 'bot',
        timestamp: new Date()
      };

      setTimeout(() => {
        setMessages(prev => [...prev, botMessage]);
        setIsLoading(false);
      }, 1500);

    } catch (error) {
      console.error('Error sending message:', error);
      toast.error('Failed to get response. Please try again.');
      setIsLoading(false);
    }
  };

  const simulateAIResponse = async (userMessage) => {
    const lowerMessage = userMessage.toLowerCase();
    
    // Career exploration responses
    if (lowerMessage.includes('career') && lowerMessage.includes('technology')) {
      return "Based on current market trends, here are some excellent technology career paths:\n\n🚀 **Software Development**: High demand for full-stack, mobile, and AI developers\n💡 **Data Science/AI**: Growing field with excellent prospects\n🔒 **Cybersecurity**: Critical need with competitive salaries\n☁️ **Cloud Engineering**: Essential for modern businesses\n🎨 **UX/UI Design**: Bridge between technology and user experience\n\nWould you like me to elaborate on any of these paths or discuss specific skills needed?";
    }
    
    if (lowerMessage.includes('data science') && lowerMessage.includes('skill')) {
      return "To excel in data science, focus on developing these key skills:\n\n📊 **Technical Skills**:\n• Python/R programming\n• SQL for database queries\n• Machine Learning algorithms\n• Data visualization (Tableau, PowerBI)\n• Statistics and mathematics\n\n🧠 **Soft Skills**:\n• Problem-solving and critical thinking\n• Communication and storytelling\n• Business acumen\n• Project management\n\n📚 **Recommended Learning Path**:\n1. Start with Python basics\n2. Learn pandas and numpy\n3. Study statistics and probability\n4. Practice with real datasets\n5. Build portfolio projects\n\nWould you like specific course recommendations or project ideas?";
    }
    
    if (lowerMessage.includes('trending') && lowerMessage.includes('career')) {
      return "Here are the top trending careers for 2024:\n\n🤖 **AI/ML Engineer**: Average salary $150K+\n📱 **Mobile App Developer**: Growing with remote work\n🔐 **Cybersecurity Specialist**: Critical shortage of professionals\n🌱 **Sustainability Consultant**: Green economy expansion\n🏥 **Healthcare Technology**: Digital health revolution\n💰 **Fintech Developer**: Financial technology boom\n📊 **Data Analyst**: Data-driven decision making\n🎯 **Digital Marketing Specialist**: E-commerce growth\n\n**Key Growth Factors:**\n• Remote work capabilities\n• High salary potential\n• Job security and demand\n• Innovation opportunities\n\nWhich of these interests you most?";
    }
    
    if (lowerMessage.includes('transition') && (lowerMessage.includes('engineering') || lowerMessage.includes('management'))) {
      return "Transitioning from engineering to management is a common and rewarding path! Here's a strategic approach:\n\n🎯 **Step 1: Develop Leadership Skills**\n• Lead small projects or initiatives\n• Mentor junior developers\n• Take on cross-functional responsibilities\n\n📈 **Step 2: Business Acumen**\n• Learn about budgeting and project management\n• Understand your company's business model\n• Study market trends and competition\n\n🗣️ **Step 3: Communication Skills**\n• Practice presenting to stakeholders\n• Improve written communication\n• Learn conflict resolution\n\n📚 **Recommended Actions**:\n• Pursue MBA or management certification\n• Join leadership training programs\n• Find a management mentor\n• Start with team lead or senior engineer roles\n\n**Timeline**: Typically 2-3 years for a smooth transition\n\nWhat's your current experience level and main concerns about this transition?";
    }
    
    // Default responses based on keywords
    if (lowerMessage.includes('salary') || lowerMessage.includes('pay')) {
      return "Salary considerations are important! Here are some tips:\n\n💰 **Research Tools**:\n• Glassdoor, PayScale, levels.fyi\n• Industry reports and surveys\n• Network with professionals\n\n📈 **Factors Affecting Salary**:\n• Location and cost of living\n• Years of experience\n• Company size and industry\n• Specific skills and certifications\n• Negotiation skills\n\n🎯 **Maximizing Earning Potential**:\n• Continuously upskill\n• Build a strong portfolio\n• Get relevant certifications\n• Consider remote opportunities\n\nWhat specific role or industry are you curious about?";
    }
    
    if (lowerMessage.includes('skill') || lowerMessage.includes('learn')) {
      return "Skill development is key to career success! Here's my recommendation:\n\n🎯 **Identify Your Goals**:\n• What career do you want?\n• What skills are required?\n• What's your timeline?\n\n📚 **Learning Strategies**:\n• Online courses (Coursera, edX, Udemy)\n• Hands-on projects\n• Industry certifications\n• Mentorship and networking\n\n⭐ **Most In-Demand Skills 2024**:\n• AI/Machine Learning\n• Cloud Computing (AWS, Azure)\n• Data Analysis\n• Digital Marketing\n• Project Management\n\n🚀 **Pro Tips**:\n• Learn by doing, not just watching\n• Build a portfolio of projects\n• Join communities and forums\n• Practice regularly\n\nWhat specific skill would you like to develop?";
    }
    
    if (lowerMessage.includes('resume') || lowerMessage.includes('cv')) {
      return "A strong resume is crucial for career success! Here are key tips:\n\n📝 **Structure**:\n• Clear contact information\n• Professional summary (2-3 lines)\n• Skills section with relevant keywords\n• Work experience (reverse chronological)\n• Education and certifications\n\n✨ **Content Tips**:\n• Use action verbs (achieved, led, developed)\n• Quantify accomplishments (increased by 20%)\n• Tailor for each job application\n• Include relevant keywords from job posting\n• Keep it 1-2 pages maximum\n\n🎯 **Common Mistakes to Avoid**:\n• Generic, one-size-fits-all approach\n• Typos and formatting issues\n• Including irrelevant information\n• Not showcasing achievements\n\n💡 **Modern Resume Features**:\n• ATS-friendly formatting\n• LinkedIn profile link\n• Portfolio/GitHub links\n• Professional email address\n\nWould you like specific advice for your industry or experience level?";
    }
    
    // Default general response
    return "That's an interesting question! As your AI Career Advisor, I can help you with:\n\n🎯 **Career Exploration**\n• Finding the right career path\n• Industry insights and trends\n• Salary expectations\n\n📈 **Skill Development**\n• Identifying key skills to learn\n• Learning resources and strategies\n• Certification recommendations\n\n💼 **Professional Growth**\n• Resume and interview tips\n• Networking strategies\n• Career transition advice\n\n🤖 **Emerging Fields**\n• AI and technology careers\n• Remote work opportunities\n• Future-proof skills\n\nCould you be more specific about what aspect of your career you'd like to discuss? I'm here to provide personalized guidance!";
  };

  const handleClearChat = () => {
    setMessages([
      {
        id: 1,
        text: "Hello! I'm your AI Career Advisor. I'm here to help you with career guidance, skill development, and professional growth. How can I assist you today?",
        sender: 'bot',
        timestamp: new Date()
      }
    ]);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <Paper elevation={3} sx={{ height: '80vh', display: 'flex', flexDirection: 'column', borderRadius: 2 }}>
          {/* Header */}
          <Box sx={{ 
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', 
            color: 'white', 
            p: 3,
            borderRadius: '8px 8px 0 0'
          }}>
            <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                <Avatar sx={{ bgcolor: 'rgba(255,255,255,0.2)' }}>
                  <BotIcon />
                </Avatar>
                <Box>
                  <Typography variant="h5" sx={{ fontWeight: 600 }}>
                    AI Career Advisor
                  </Typography>
                  <Typography variant="body2" sx={{ opacity: 0.9 }}>
                    Your personal career guidance assistant
                  </Typography>
                </Box>
              </Box>
              <IconButton onClick={handleClearChat} sx={{ color: 'white' }}>
                <ClearIcon />
              </IconButton>
            </Box>
          </Box>

          {/* Suggested Questions */}
          {messages.length === 1 && (
            <Box sx={{ p: 3, borderBottom: '1px solid', borderColor: 'divider' }}>
              <Typography variant="subtitle1" gutterBottom sx={{ fontWeight: 600, mb: 2 }}>
                💡 Suggested Questions
              </Typography>
              <Grid container spacing={2}>
                {suggestedQuestions.map((question, index) => (
                  <Grid item xs={12} md={6} key={index}>
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: index * 0.1, duration: 0.3 }}
                    >
                      <Card 
                        sx={{ 
                          cursor: 'pointer',
                          transition: 'all 0.2s ease',
                          '&:hover': {
                            transform: 'translateY(-2px)',
                            boxShadow: 3
                          }
                        }}
                        onClick={() => handleSendMessage(question.text)}
                      >
                        <CardContent sx={{ p: 2 }}>
                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 1 }}>
                            {question.icon}
                            <Chip label={question.category} size="small" color="primary" />
                          </Box>
                          <Typography variant="body2" sx={{ lineHeight: 1.4 }}>
                            {question.text}
                          </Typography>
                        </CardContent>
                      </Card>
                    </motion.div>
                  </Grid>
                ))}
              </Grid>
            </Box>
          )}

          {/* Messages */}
          <Box sx={{ 
            flex: 1, 
            overflow: 'auto', 
            p: 2,
            backgroundColor: '#f8f9fa'
          }}>
            <AnimatePresence>
              {messages.map((message, index) => (
                <motion.div
                  key={message.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.3, delay: index * 0.1 }}
                  sx={{ mb: 2 }}
                >
                  <Box
                    sx={{
                      display: 'flex',
                      justifyContent: message.sender === 'user' ? 'flex-end' : 'flex-start',
                      mb: 2
                    }}
                  >
                    <Box
                      sx={{
                        display: 'flex',
                        alignItems: 'flex-start',
                        gap: 1,
                        maxWidth: '70%',
                        flexDirection: message.sender === 'user' ? 'row-reverse' : 'row'
                      }}
                    >
                      <Avatar
                        sx={{
                          bgcolor: message.sender === 'user' ? 'primary.main' : 'secondary.main',
                          width: 32,
                          height: 32
                        }}
                      >
                        {message.sender === 'user' ? <PersonIcon /> : <BotIcon />}
                      </Avatar>
                      <Paper
                        elevation={1}
                        sx={{
                          p: 2,
                          backgroundColor: message.sender === 'user' 
                            ? 'primary.main' 
                            : 'white',
                          color: message.sender === 'user' ? 'white' : 'text.primary',
                          borderRadius: 2,
                          position: 'relative'
                        }}
                      >
                        <Typography variant="body1" sx={{ 
                          whiteSpace: 'pre-wrap',
                          lineHeight: 1.5
                        }}>
                          {message.text}
                        </Typography>
                        <Typography 
                          variant="caption" 
                          sx={{ 
                            opacity: 0.7,
                            display: 'block',
                            mt: 1,
                            fontSize: '0.75rem'
                          }}
                        >
                          {message.timestamp.toLocaleTimeString()}
                        </Typography>
                      </Paper>
                    </Box>
                  </Box>
                </motion.div>
              ))}
            </AnimatePresence>
            
            {isLoading && (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ duration: 0.3 }}
              >
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                  <Avatar sx={{ bgcolor: 'secondary.main', width: 32, height: 32 }}>
                    <BotIcon />
                  </Avatar>
                  <Paper elevation={1} sx={{ p: 2, borderRadius: 2 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <CircularProgress size={16} />
                      <Typography variant="body2" color="text.secondary">
                        AI is thinking...
                      </Typography>
                    </Box>
                  </Paper>
                </Box>
              </motion.div>
            )}
            <div ref={messagesEndRef} />
          </Box>

          <Divider />

          {/* Input */}
          <Box sx={{ p: 2 }}>
            <Box sx={{ display: 'flex', gap: 1, alignItems: 'flex-end' }}>
              <TextField
                fullWidth
                multiline
                maxRows={4}
                placeholder="Ask me anything about your career..."
                value={inputMessage}
                onChange={(e) => setInputMessage(e.target.value)}
                onKeyPress={handleKeyPress}
                disabled={isLoading}
                variant="outlined"
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 3,
                    backgroundColor: 'grey.50'
                  }
                }}
              />
              <Button
                variant="contained"
                onClick={() => handleSendMessage()}
                disabled={!inputMessage.trim() || isLoading}
                sx={{ 
                  minWidth: 48, 
                  height: 56, 
                  borderRadius: 3,
                  background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
                }}
              >
                <SendIcon />
              </Button>
            </Box>
          </Box>
        </Paper>
      </motion.div>
    </Container>
  );
};

export default Chatbot;
