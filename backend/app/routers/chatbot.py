from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import re

from app.database.database import get_db
from app.models.models import User, ChatSession, ChatMessage, CareerPath, LearningResource
from app.routers.auth import get_current_active_user

router = APIRouter()

# Pydantic models
class ChatMessageRequest(BaseModel):
    message: str
    session_id: Optional[int] = None

class ChatMessageResponse(BaseModel):
    message: str
    response: str
    confidence: float
    suggestions: List[str]
    session_id: int
    timestamp: datetime

class ChatSessionResponse(BaseModel):
    id: int
    session_start: datetime
    is_active: bool
    message_count: int

class CareerChatbot:
    """Rule-based chatbot for career guidance"""
    
    def __init__(self):
        self.career_keywords = {
            "engineering": ["engineer", "engineering", "technology", "tech", "software", "computer"],
            "medicine": ["doctor", "medical", "medicine", "mbbs", "health", "hospital"],
            "business": ["business", "commerce", "finance", "banking", "management", "entrepreneur"],
            "arts": ["arts", "creative", "design", "writing", "literature", "history"],
            "science": ["science", "research", "physics", "chemistry", "biology", "mathematics"],
            "teaching": ["teacher", "teaching", "education", "professor", "academic"],
            "law": ["law", "legal", "lawyer", "advocate", "justice"],
            "agriculture": ["agriculture", "farming", "crops", "rural", "agri"]
        }
        
        self.stream_keywords = {
            "science": ["science", "pcm", "pcb", "physics", "chemistry", "biology", "math"],
            "commerce": ["commerce", "business", "accounting", "economics", "finance"],
            "arts": ["arts", "humanities", "history", "geography", "psychology"],
            "vocational": ["vocational", "iti", "polytechnic", "technical", "trade"]
        }
        
        # Common responses
        self.responses = {
            "greeting": [
                "Hello! I'm your AI career guidance assistant. I'm here to help you explore career options and academic streams. What would you like to know?",
                "Hi there! Welcome to your career guidance chat. How can I help you today?",
                "Greetings! I'm here to assist you with career and academic guidance. What questions do you have?"
            ],
            "stream_general": "Academic streams in India typically include Science (with PCM or PCB), Commerce, Arts/Humanities, and Vocational training. Each stream opens different career opportunities.",
            "career_general": "There are numerous career options available today across technology, healthcare, business, creative fields, and more. Your choice should align with your interests, skills, and market opportunities.",
            "skills_advice": "Focus on developing both technical skills relevant to your field and soft skills like communication, problem-solving, and leadership. These are valuable in any career.",
            "default": "That's an interesting question! While I can help with career and academic guidance, you might want to discuss this with a career counselor for more detailed advice."
        }
    
    def analyze_message(self, message: str) -> Dict[str, Any]:
        """Analyze user message and determine intent"""
        message = message.lower().strip()
        
        # Check for greetings
        greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
        if any(greeting in message for greeting in greetings):
            return {"intent": "greeting", "confidence": 0.9}
        
        # Check for stream-related queries
        for stream, keywords in self.stream_keywords.items():
            if any(keyword in message for keyword in keywords):
                return {"intent": "stream_info", "stream": stream, "confidence": 0.8}
        
        # Check for career-related queries
        for career, keywords in self.career_keywords.items():
            if any(keyword in message for keyword in keywords):
                return {"intent": "career_info", "career": career, "confidence": 0.8}
        
        # Check for specific question types
        if any(word in message for word in ["what", "which", "how", "when", "where", "why"]):
            if "stream" in message or "subject" in message:
                return {"intent": "stream_general", "confidence": 0.7}
            elif "career" in message or "job" in message:
                return {"intent": "career_general", "confidence": 0.7}
            elif "skill" in message:
                return {"intent": "skills_advice", "confidence": 0.7}
        
        return {"intent": "general", "confidence": 0.5}
    
    def generate_response(self, intent_data: Dict[str, Any], db: Session) -> Dict[str, Any]:
        """Generate response based on intent analysis"""
        intent = intent_data["intent"]
        confidence = intent_data["confidence"]
        
        if intent == "greeting":
            import random
            response = random.choice(self.responses["greeting"])
            suggestions = [
                "Tell me about Science stream",
                "What careers are available in Commerce?",
                "How do I choose the right stream?",
                "What skills should I develop?"
            ]
        
        elif intent == "stream_info":
            stream = intent_data["stream"].title()
            response = self.get_stream_info(stream, db)
            suggestions = [
                f"What careers are available in {stream}?",
                f"What subjects are in {stream} stream?",
                "How do I prepare for entrance exams?",
                "Tell me about other streams"
            ]
        
        elif intent == "career_info":
            career = intent_data["career"]
            response = self.get_career_info(career, db)
            suggestions = [
                f"What education is needed for {career}?",
                f"What is the salary range in {career}?",
                "Tell me about related careers",
                "What skills do I need?"
            ]
        
        elif intent == "stream_general":
            response = self.responses["stream_general"]
            suggestions = [
                "Tell me about Science stream",
                "What is Commerce stream?",
                "Explain Arts stream",
                "What are vocational courses?"
            ]
        
        elif intent == "career_general":
            response = self.responses["career_general"]
            suggestions = [
                "Show me engineering careers",
                "What about medical careers?",
                "Business career options",
                "Creative career paths"
            ]
        
        elif intent == "skills_advice":
            response = self.responses["skills_advice"]
            suggestions = [
                "Technical skills for my stream",
                "Communication skills importance",
                "Leadership development",
                "Problem-solving skills"
            ]
        
        else:
            response = self.responses["default"]
            suggestions = [
                "Tell me about academic streams",
                "What careers should I consider?",
                "How to choose the right path?",
                "Skills I should develop"
            ]
        
        return {
            "response": response,
            "confidence": confidence,
            "suggestions": suggestions
        }
    
    def get_stream_info(self, stream: str, db: Session) -> str:
        """Get detailed information about a specific stream"""
        stream_info = {
            "Science": {
                "description": "Science stream focuses on scientific subjects and is ideal for students interested in technology, medicine, research, and engineering.",
                "subjects": "Mathematics, Physics, Chemistry, Biology (for PCB) or Computer Science (for PCM)",
                "careers": "Engineering, Medicine, Research, Data Science, Biotechnology, Pharmacy"
            },
            "Commerce": {
                "description": "Commerce stream deals with business, trade, and financial activities, perfect for future entrepreneurs and business professionals.",
                "subjects": "Accountancy, Business Studies, Economics, Mathematics, English",
                "careers": "Chartered Accountancy, Business Management, Banking, Finance, Marketing, Entrepreneurship"
            },
            "Arts": {
                "description": "Arts/Humanities stream focuses on human society, culture, and creative expression, ideal for critical thinkers and creative individuals.",
                "subjects": "History, Geography, Political Science, Psychology, Literature, Fine Arts, Philosophy",
                "careers": "Civil Services, Media, Teaching, Psychology, Design, Law, Social Work"
            },
            "Vocational": {
                "description": "Vocational training provides practical skills and hands-on experience for specific trades and technical careers.",
                "subjects": "Technical subjects, practical training, industry-specific skills",
                "careers": "Technical trades, Hospitality, Automotive, Construction, Healthcare support"
            }
        }
        
        if stream in stream_info:
            info = stream_info[stream]
            return f"{info['description']}\n\n📚 Key Subjects: {info['subjects']}\n\n💼 Career Options: {info['careers']}"
        
        return f"I'd be happy to help you learn about the {stream} stream. Let me know what specific aspect you'd like to know more about!"
    
    def get_career_info(self, career_keyword: str, db: Session) -> str:
        """Get information about specific career paths"""
        # Try to find matching careers in database
        careers = db.query(CareerPath).filter(
            CareerPath.name.ilike(f"%{career_keyword}%"),
            CareerPath.is_active == True
        ).limit(3).all()
        
        if careers:
            response = f"Here's what I found about {career_keyword}-related careers:\n\n"
            for career in careers:
                response += f"🎯 **{career.name}**: {career.description}\n"
                if career.education_requirements:
                    response += f"📚 Education: {career.education_requirements}\n"
                if career.salary_range:
                    response += f"💰 Salary Range: {career.salary_range}\n\n"
        else:
            # Fallback with general information
            career_info = {
                "engineering": "Engineering involves applying scientific and mathematical principles to design and build systems, structures, and products. Popular branches include Computer Science, Mechanical, Civil, Electrical, and more.",
                "medicine": "Medical professionals diagnose, treat, and prevent diseases. This field requires MBBS degree followed by specialization. It's a noble profession with excellent job security.",
                "business": "Business careers involve managing organizations, finances, and commercial activities. Options include management, finance, marketing, entrepreneurship, and consulting.",
                "arts": "Creative careers allow expression through various mediums like visual arts, writing, music, design, and media. These fields value creativity and originality."
            }
            
            response = career_info.get(career_keyword, "This is a great career field to explore! I'd recommend researching specific roles, educational requirements, and growth prospects in this area.")
        
        return response

# Global chatbot instance
chatbot = CareerChatbot()

# API Routes
@router.post("/chat", response_model=ChatMessageResponse)
async def chat_with_bot(
    request: ChatMessageRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Send a message to the chatbot and get a response"""
    
    # Get or create chat session
    if request.session_id:
        session = db.query(ChatSession).filter(
            ChatSession.id == request.session_id,
            ChatSession.user_id == current_user.id,
            ChatSession.is_active == True
        ).first()
        
        if not session:
            raise HTTPException(status_code=404, detail="Chat session not found")
    else:
        # Create new session
        session = ChatSession(user_id=current_user.id)
        db.add(session)
        db.commit()
        db.refresh(session)
    
    # Analyze the message
    intent_data = chatbot.analyze_message(request.message)
    
    # Generate response
    bot_response = chatbot.generate_response(intent_data, db)
    
    # Save user message
    user_message = ChatMessage(
        session_id=session.id,
        message_type="user",
        content=request.message
    )
    db.add(user_message)
    
    # Save bot response
    bot_message = ChatMessage(
        session_id=session.id,
        message_type="bot",
        content=bot_response["response"],
        confidence_score=bot_response["confidence"]
    )
    db.add(bot_message)
    
    db.commit()
    
    return ChatMessageResponse(
        message=request.message,
        response=bot_response["response"],
        confidence=bot_response["confidence"],
        suggestions=bot_response["suggestions"],
        session_id=session.id,
        timestamp=datetime.utcnow()
    )

@router.get("/sessions", response_model=List[ChatSessionResponse])
async def get_chat_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all chat sessions for the current user"""
    sessions = db.query(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).order_by(ChatSession.session_start.desc()).all()
    
    session_responses = []
    for session in sessions:
        message_count = db.query(ChatMessage).filter(
            ChatMessage.session_id == session.id
        ).count()
        
        session_responses.append(ChatSessionResponse(
            id=session.id,
            session_start=session.session_start,
            is_active=session.is_active,
            message_count=message_count
        ))
    
    return session_responses

@router.get("/sessions/{session_id}/messages")
async def get_session_messages(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all messages from a specific chat session"""
    session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    
    messages = db.query(ChatMessage).filter(
        ChatMessage.session_id == session_id
    ).order_by(ChatMessage.timestamp).all()
    
    return [
        {
            "id": msg.id,
            "message_type": msg.message_type,
            "content": msg.content,
            "timestamp": msg.timestamp,
            "confidence_score": msg.confidence_score
        }
        for msg in messages
    ]

@router.delete("/sessions/{session_id}")
async def delete_chat_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a chat session and all its messages"""
    session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    
    # Delete all messages in the session
    db.query(ChatMessage).filter(ChatMessage.session_id == session_id).delete()
    
    # Delete the session
    db.delete(session)
    db.commit()
    
    return {"message": "Chat session deleted successfully"}

@router.post("/sessions/{session_id}/end")
async def end_chat_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """End a chat session"""
    session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    
    session.is_active = False
    session.session_end = datetime.utcnow()
    db.commit()
    
    return {"message": "Chat session ended successfully"}

@router.get("/suggestions")
async def get_chat_suggestions():
    """Get common chat suggestions to help users start conversations"""
    suggestions = [
        "What is the Science stream?",
        "Tell me about engineering careers",
        "How do I choose between PCM and PCB?",
        "What careers are available in Commerce?",
        "Is Arts stream good for me?",
        "What are vocational courses?",
        "How to become a doctor?",
        "Best careers in technology?",
        "What skills should I develop?",
        "How to prepare for entrance exams?",
        "Creative career options",
        "Business career paths"
    ]
    
    return {"suggestions": suggestions}
