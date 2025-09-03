from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    grade = Column(String, default="10")
    school = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    quiz_attempts = relationship("QuizAttempt", back_populates="user")
    chat_sessions = relationship("ChatSession", back_populates="user")

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    question_text = Column(Text, nullable=False)
    category = Column(String, nullable=False)  # logical_reasoning, creativity, social_skills, leadership, practical_abilities
    question_type = Column(String, default="multiple_choice")
    options = Column(JSON)  # Store options as JSON
    correct_answer = Column(String, nullable=True)
    scoring_weights = Column(JSON)  # Weights for different streams
    difficulty_level = Column(Integer, default=1)  # 1-5 scale
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    attempt_date = Column(DateTime, default=datetime.utcnow)
    total_score = Column(Float, default=0.0)
    category_scores = Column(JSON)  # Scores by category
    recommended_stream = Column(String, nullable=True)
    recommended_careers = Column(JSON)  # List of recommended careers
    confidence_score = Column(Float, default=0.0)
    completed = Column(Boolean, default=False)
    time_taken = Column(Integer, nullable=True)  # Time in minutes
    
    # Relationships
    user = relationship("User", back_populates="quiz_attempts")
    answers = relationship("QuizAnswer", back_populates="quiz_attempt")

class QuizAnswer(Base):
    __tablename__ = "quiz_answers"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_attempt_id = Column(Integer, ForeignKey("quiz_attempts.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    selected_answer = Column(String, nullable=False)
    score = Column(Float, default=0.0)
    time_spent = Column(Integer, nullable=True)  # Time in seconds
    
    # Relationships
    quiz_attempt = relationship("QuizAttempt", back_populates="answers")
    question = relationship("Question")

class CareerPath(Base):
    __tablename__ = "career_paths"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    required_stream = Column(String, nullable=False)
    required_skills = Column(JSON)  # List of required skills
    salary_range = Column(String, nullable=True)
    growth_prospects = Column(String, nullable=True)
    education_requirements = Column(Text, nullable=True)
    work_environment = Column(Text, nullable=True)
    related_subjects = Column(JSON)  # Subjects that align with this career
    personality_traits = Column(JSON)  # Personality traits that fit this career
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

class LearningResource(Base):
    __tablename__ = "learning_resources"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    resource_type = Column(String, nullable=False)  # course, book, video, website
    url = Column(String, nullable=True)
    provider = Column(String, nullable=True)
    skill_category = Column(String, nullable=False)
    difficulty_level = Column(String, default="beginner")  # beginner, intermediate, advanced
    duration = Column(String, nullable=True)
    cost = Column(String, default="free")  # free, paid
    rating = Column(Float, nullable=True)
    target_stream = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

class ChatSession(Base):
    __tablename__ = "chat_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    session_start = Column(DateTime, default=datetime.utcnow)
    session_end = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    user = relationship("User", back_populates="chat_sessions")
    messages = relationship("ChatMessage", back_populates="session")

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("chat_sessions.id"))
    message_type = Column(String, nullable=False)  # user, bot
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    confidence_score = Column(Float, nullable=True)
    
    # Relationships
    session = relationship("ChatSession", back_populates="messages")

class RecommendationRule(Base):
    __tablename__ = "recommendation_rules"
    
    id = Column(Integer, primary_key=True, index=True)
    rule_name = Column(String, nullable=False)
    conditions = Column(JSON)  # Conditions for applying this rule
    recommended_stream = Column(String, nullable=False)
    weight = Column(Float, default=1.0)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
