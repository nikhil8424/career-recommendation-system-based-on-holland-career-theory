# 🎓 AI-Based Career Guidance Web Application

## 🌟 Overview
A comprehensive, AI-powered web application specifically designed for Grade 10 students to help them make informed decisions about their academic streams and explore exciting career paths. The platform combines cutting-edge artificial intelligence with user-friendly design to provide personalized career guidance.

## ✨ Key Features

### 🧠 **Intelligent Assessment System**
- **Multi-Category Quiz**: Comprehensive assessment covering:
  - 🔬 Logical Reasoning
  - 🎨 Creativity & Innovation
  - 👥 Social Skills & Communication
  - 👑 Leadership Abilities
  - 🔧 Practical & Technical Skills
- **50+ Carefully Crafted Questions** with adaptive scoring
- **Real-time Progress Tracking** with instant feedback

### 🤖 **AI-Powered Recommendation Engine**
- **Hybrid AI System**: Combines rule-based logic with machine learning
- **Personalized Stream Suggestions**: Science, Commerce, Arts, Vocational
- **Career Path Recommendations** with detailed explanations
- **Confidence Scoring** for recommendation reliability
- **Detailed Analysis** of strengths and improvement areas

### 💬 **Interactive Career Chatbot**
- **24/7 Career Guidance** through intelligent chatbot
- **Natural Language Processing** for career queries
- **Context-Aware Responses** based on user profile
- **Integration with Assessment Data** for personalized advice

### 📚 **Curated Learning Resources**
- **Personalized Course Recommendations**
- **Skill Development Programs** aligned with career goals
- **Progress Tracking** and learning analytics
- **Resource Filtering** by stream, difficulty, and type

### 📊 **Comprehensive Dashboard**
- **Progress Analytics** with visual charts
- **Assessment History** and comparison tools
- **Personalized Insights** and recommendations
- **Goal Setting** and tracking features

### 🎯 **Academic Streams Covered**
- 🔬 **Science Stream**:
  - PCM (Physics, Chemistry, Mathematics)
  - PCB (Physics, Chemistry, Biology)
- 💼 **Commerce Stream**:
  - With/without Mathematics options
- 🎨 **Arts & Humanities**:
  - Literature, History, Psychology, Fine Arts
- 🔧 **Vocational Training**:
  - Technical trades and practical skills

## 🏗️ Technology Stack

### **Backend**
- **FastAPI** - High-performance Python web framework
- **SQLAlchemy** - Advanced ORM with database management
- **Scikit-learn** - Machine learning algorithms
- **JWT Authentication** - Secure user management
- **Pydantic** - Data validation and serialization

### **Frontend**
- **React.js 18** - Modern component-based UI
- **Material-UI (MUI)** - Beautiful, responsive design system
- **React Query** - Efficient data fetching and caching
- **Framer Motion** - Smooth animations and transitions
- **React Hook Form** - Form management and validation

### **Database & Storage**
- **SQLite** - Development database
- **PostgreSQL** - Production database option
- **Comprehensive Data Models** for users, assessments, and resources

### **AI & Machine Learning**
- **Custom Recommendation Engine** with hybrid approach
- **Rule-based Logic** for initial filtering
- **Machine Learning Models** for personalized suggestions
- **Natural Language Processing** for chatbot functionality

## 📁 Project Structure
```
AIproject/
├── 🐍 backend/                    # Python FastAPI Backend
│   ├── app/
│   │   ├── models/                # Database Models
│   │   ├── routers/               # API Endpoints
│   │   │   ├── auth.py           # Authentication
│   │   │   ├── quiz.py           # Quiz Management
│   │   │   ├── recommendations.py # AI Recommendations
│   │   │   ├── chatbot.py        # Chatbot Logic
│   │   │   ├── resources.py      # Learning Resources
│   │   │   └── dashboard.py      # User Analytics
│   │   ├── ai/                   # AI Recommendation Engine
│   │   │   └── recommendation_engine.py
│   │   ├── database/             # Database Configuration
│   │   └── services/             # Business Logic
│   ├── requirements.txt          # Python Dependencies
│   ├── main.py                   # Application Entry Point
│   └── Dockerfile               # Docker Configuration
│
├── ⚛️ frontend/                   # React.js Frontend
│   ├── src/
│   │   ├── components/           # Reusable UI Components
│   │   │   ├── layout/          # Navigation, Footer
│   │   │   └── auth/            # Authentication Components
│   │   ├── pages/               # Page Components
│   │   │   ├── Home.js          # Landing Page
│   │   │   ├── Dashboard.js     # User Dashboard
│   │   │   ├── Quiz.js          # Assessment Interface
│   │   │   ├── Results.js       # Results Display
│   │   │   ├── Chatbot.js       # AI Chat Interface
│   │   │   └── Resources.js     # Learning Resources
│   │   ├── context/             # React Context (Auth, etc.)
│   │   ├── services/            # API Integration
│   │   └── utils/               # Utility Functions
│   ├── package.json             # Node.js Dependencies
│   ├── Dockerfile              # Docker Configuration
│   └── public/                 # Static Assets
│
├── 🐳 docker-compose.yml          # Multi-container Setup
├── 🛠️ setup.py                   # Automated Setup Script
└── 📖 README.md                  # This File
```

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Clone the repository
git clone <repository-url>
cd AIproject

# Run the automated setup script
python setup.py
```

### Option 2: Manual Setup

#### Prerequisites
- 🐍 **Python 3.8+**
- 📦 **Node.js 16+** and npm
- 🔧 **Git** (for cloning)

#### Backend Setup
```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm start
```

### Option 3: Docker Setup
```bash
# Build and run with Docker Compose
docker-compose up --build
```

## 🌐 Access URLs
- **🎨 Frontend Application**: http://localhost:3000
- **🔌 Backend API**: http://localhost:8000
- **📚 API Documentation**: http://localhost:8000/docs
- **🔍 Interactive API**: http://localhost:8000/redoc

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/token` - User login
- `GET /api/auth/me` - Get current user profile

### Assessment System
- `GET /api/quiz/questions` - Fetch quiz questions
- `POST /api/quiz/submit` - Submit quiz answers
- `GET /api/quiz/attempts` - Get user's quiz history

### AI Recommendations
- `POST /api/recommendations/analyze` - Analyze user scores
- `POST /api/recommendations/detailed` - Get comprehensive recommendations
- `GET /api/recommendations/streams` - Get stream information

### Learning Resources
- `GET /api/resources/` - Get learning resources
- `GET /api/resources/recommended` - Get personalized resources
- `GET /api/resources/categories` - Get resource categories

### Interactive Chatbot
- `POST /api/chatbot/chat` - Send message to chatbot
- `GET /api/chatbot/sessions` - Get chat sessions
- `GET /api/chatbot/suggestions` - Get conversation starters

### User Dashboard
- `GET /api/dashboard/stats` - Get user statistics
- `GET /api/dashboard/insights` - Get personalized insights
- `GET /api/dashboard/activity-summary` - Get activity data

## 🎯 Key Features Implementation

### 1. 🧠 **Advanced AI Assessment**
- **Multi-dimensional Analysis**: Evaluates 5 core skill categories
- **Adaptive Scoring**: Dynamic question weighting based on responses
- **Psychological Profiling**: Personality and interest analysis
- **Bias Prevention**: Ensures fair assessment across demographics

### 2. 🤖 **Hybrid Recommendation System**
- **Rule-based Engine**: Expert knowledge for initial filtering
- **Machine Learning**: Collaborative filtering and content-based recommendations
- **Confidence Scoring**: Reliability metrics for each recommendation
- **Continuous Learning**: System improves with more user data

### 3. 💬 **Intelligent Chatbot**
- **Intent Recognition**: Understands user queries about careers
- **Contextual Responses**: Considers user's assessment results
- **Knowledge Base**: Comprehensive information about careers and streams
- **Conversation Memory**: Maintains context across chat sessions

### 4. 📊 **Advanced Analytics**
- **Progress Tracking**: Visual representation of skill development
- **Comparative Analysis**: Benchmark against peer groups
- **Predictive Insights**: Future career trajectory predictions
- **Personalized Recommendations**: Tailored learning paths

## 🔮 Future Roadmap

### Phase 2: Enhanced Features
- 📱 **Mobile Application** (React Native)
- 🎓 **Parent/Teacher Dashboard** with progress monitoring
- 🌍 **Multilingual Support** (Hindi, regional languages)
- 🎥 **Video-based Assessment** for practical skills

### Phase 3: Advanced AI
- 🧠 **Deep Learning Models** for personality analysis
- 🔍 **Computer Vision** for skill assessment
- 📈 **Predictive Analytics** for career success probability
- 🤝 **Social Learning** features and peer comparison

### Phase 4: Ecosystem Integration
- 🏫 **School Integration** with academic performance data
- 📚 **University Partnerships** for direct admissions
- 💼 **Industry Connections** for internship opportunities
- 🏆 **Certification Programs** with recognized credentials

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 💬 Support

- **📧 Email**: support@career-guidance-ai.com
- **💬 Discord**: [Join our community](https://discord.gg/career-guidance)
- **🐛 Bug Reports**: [GitHub Issues](https://github.com/username/AIproject/issues)
- **📖 Documentation**: [Wiki](https://github.com/username/AIproject/wiki)

## 🙏 Acknowledgments

- **Educational Experts** who provided domain knowledge
- **AI/ML Community** for algorithms and best practices
- **Open Source Libraries** that made this project possible
- **Beta Testers** who provided valuable feedback

---

**Made with ❤️ for students by students**

*Empowering the next generation to make informed career decisions through artificial intelligence.*
