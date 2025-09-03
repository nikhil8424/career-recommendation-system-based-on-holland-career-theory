from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta

from app.database.database import get_db
from app.models.models import User, QuizAttempt, ChatSession, ChatMessage
from app.routers.auth import get_current_active_user

router = APIRouter()

# Pydantic models
class DashboardStats(BaseModel):
    total_quiz_attempts: int
    latest_attempt_date: Optional[datetime]
    recommended_stream: Optional[str]
    confidence_score: Optional[float]
    total_chat_sessions: int
    total_chat_messages: int
    account_created: datetime
    profile_completion: float

class CategoryProgressResponse(BaseModel):
    category: str
    latest_score: float
    improvement: Optional[float]
    trend: str  # "improving", "stable", "declining"

class QuizHistoryResponse(BaseModel):
    attempt_id: int
    attempt_date: datetime
    total_score: float
    recommended_stream: str
    confidence_score: float

class ActivitySummary(BaseModel):
    date: str
    quiz_attempts: int
    chat_messages: int

class RecommendationHistory(BaseModel):
    date: datetime
    recommended_stream: str
    confidence_score: float
    category_scores: Dict[str, float]

# API Routes
@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get overall dashboard statistics for the current user"""
    
    # Quiz statistics
    quiz_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True
    ).all()
    
    total_quiz_attempts = len(quiz_attempts)
    latest_attempt = None
    recommended_stream = None
    confidence_score = None
    
    if quiz_attempts:
        latest_attempt = max(quiz_attempts, key=lambda x: x.attempt_date)
        recommended_stream = latest_attempt.recommended_stream
        confidence_score = latest_attempt.confidence_score
    
    # Chat statistics
    chat_sessions = db.query(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).all()
    
    total_chat_sessions = len(chat_sessions)
    
    total_chat_messages = db.query(ChatMessage).join(ChatSession).filter(
        ChatSession.user_id == current_user.id,
        ChatMessage.message_type == "user"
    ).count()
    
    # Profile completion calculation
    profile_fields = [
        current_user.full_name,
        current_user.email,
        current_user.username,
        current_user.school
    ]
    completed_fields = sum(1 for field in profile_fields if field)
    profile_completion = (completed_fields / len(profile_fields)) * 100
    
    return DashboardStats(
        total_quiz_attempts=total_quiz_attempts,
        latest_attempt_date=latest_attempt.attempt_date if latest_attempt else None,
        recommended_stream=recommended_stream,
        confidence_score=confidence_score,
        total_chat_sessions=total_chat_sessions,
        total_chat_messages=total_chat_messages,
        account_created=current_user.created_at,
        profile_completion=profile_completion
    )

@router.get("/category-progress", response_model=List[CategoryProgressResponse])
async def get_category_progress(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get progress tracking for each skill category"""
    
    quiz_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True
    ).order_by(QuizAttempt.attempt_date).all()
    
    if not quiz_attempts:
        return []
    
    categories = ["logical_reasoning", "creativity", "social_skills", "leadership", "practical_abilities"]
    progress_data = []
    
    for category in categories:
        category_scores = []
        
        for attempt in quiz_attempts:
            if attempt.category_scores and category in attempt.category_scores:
                category_scores.append({
                    "score": attempt.category_scores[category],
                    "date": attempt.attempt_date
                })
        
        if not category_scores:
            continue
        
        latest_score = category_scores[-1]["score"]
        
        # Calculate improvement if there are at least 2 attempts
        improvement = None
        trend = "stable"
        
        if len(category_scores) >= 2:
            previous_score = category_scores[-2]["score"]
            improvement = latest_score - previous_score
            
            if improvement > 5:
                trend = "improving"
            elif improvement < -5:
                trend = "declining"
        
        progress_data.append(CategoryProgressResponse(
            category=category,
            latest_score=latest_score,
            improvement=improvement,
            trend=trend
        ))
    
    return progress_data

@router.get("/quiz-history", response_model=List[QuizHistoryResponse])
async def get_quiz_history(
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get user's quiz attempt history"""
    
    attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True
    ).order_by(desc(QuizAttempt.attempt_date)).limit(limit).all()
    
    return [
        QuizHistoryResponse(
            attempt_id=attempt.id,
            attempt_date=attempt.attempt_date,
            total_score=attempt.total_score,
            recommended_stream=attempt.recommended_stream or "Not determined",
            confidence_score=attempt.confidence_score
        )
        for attempt in attempts
    ]

@router.get("/activity-summary")
async def get_activity_summary(
    days: int = 30,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get daily activity summary for the last N days"""
    
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    # Get quiz attempts by date
    quiz_data = db.query(
        func.date(QuizAttempt.attempt_date).label('date'),
        func.count(QuizAttempt.id).label('count')
    ).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True,
        QuizAttempt.attempt_date >= start_date
    ).group_by(func.date(QuizAttempt.attempt_date)).all()
    
    # Get chat messages by date
    chat_data = db.query(
        func.date(ChatMessage.timestamp).label('date'),
        func.count(ChatMessage.id).label('count')
    ).join(ChatSession).filter(
        ChatSession.user_id == current_user.id,
        ChatMessage.message_type == "user",
        ChatMessage.timestamp >= start_date
    ).group_by(func.date(ChatMessage.timestamp)).all()
    
    # Create date range and combine data
    activity_summary = []
    current_date = start_date.date()
    
    # Convert query results to dictionaries for easy lookup
    quiz_dict = {item.date: item.count for item in quiz_data}
    chat_dict = {item.date: item.count for item in chat_data}
    
    while current_date <= end_date.date():
        activity_summary.append(ActivitySummary(
            date=current_date.isoformat(),
            quiz_attempts=quiz_dict.get(current_date, 0),
            chat_messages=chat_dict.get(current_date, 0)
        ))
        current_date += timedelta(days=1)
    
    return {"activity_summary": activity_summary}

@router.get("/recommendation-history", response_model=List[RecommendationHistory])
async def get_recommendation_history(
    limit: int = 5,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get history of stream recommendations"""
    
    attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True,
        QuizAttempt.recommended_stream.isnot(None)
    ).order_by(desc(QuizAttempt.attempt_date)).limit(limit).all()
    
    return [
        RecommendationHistory(
            date=attempt.attempt_date,
            recommended_stream=attempt.recommended_stream,
            confidence_score=attempt.confidence_score,
            category_scores=attempt.category_scores or {}
        )
        for attempt in attempts
    ]

@router.get("/insights")
async def get_personal_insights(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get personalized insights and recommendations"""
    
    # Get latest quiz attempt
    latest_attempt = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True
    ).order_by(desc(QuizAttempt.attempt_date)).first()
    
    insights = []
    
    if not latest_attempt:
        insights.append({
            "type": "welcome",
            "title": "Welcome to Career Guidance!",
            "message": "Take your first skills assessment to get personalized career recommendations.",
            "action": "Start Assessment"
        })
        return {"insights": insights}
    
    # Analyze category scores
    if latest_attempt.category_scores:
        category_scores = latest_attempt.category_scores
        
        # Find strongest category
        strongest_category = max(category_scores, key=category_scores.get)
        strongest_score = category_scores[strongest_category]
        
        if strongest_score >= 80:
            insights.append({
                "type": "strength",
                "title": f"Exceptional {strongest_category.replace('_', ' ').title()} Skills",
                "message": f"Your {strongest_category.replace('_', ' ')} score of {strongest_score:.1f}% is outstanding! This is a key strength to leverage in your career choice.",
                "action": f"Explore {strongest_category.replace('_', ' ')} careers"
            })
        
        # Find areas for improvement
        weak_categories = [cat for cat, score in category_scores.items() if score < 50]
        if weak_categories:
            weakest = min(weak_categories, key=lambda cat: category_scores[cat])
            insights.append({
                "type": "improvement",
                "title": f"Develop {weakest.replace('_', ' ').title()} Skills",
                "message": f"Your {weakest.replace('_', ' ')} skills could benefit from focused development. We have resources to help you improve.",
                "action": "Find Learning Resources"
            })
    
    # Check for consistent recommendations
    recent_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True,
        QuizAttempt.recommended_stream.isnot(None)
    ).order_by(desc(QuizAttempt.attempt_date)).limit(3).all()
    
    if len(recent_attempts) >= 2:
        streams = [attempt.recommended_stream for attempt in recent_attempts]
        if len(set(streams)) == 1:  # All same stream
            insights.append({
                "type": "confirmation",
                "title": f"Consistent {streams[0]} Stream Recommendation",
                "message": f"Your last {len(recent_attempts)} assessments all recommend {streams[0]} stream. This shows strong alignment with your interests and abilities.",
                "action": f"Explore {streams[0]} careers"
            })
    
    # Time-based insights
    days_since_last_quiz = (datetime.utcnow() - latest_attempt.attempt_date).days
    if days_since_last_quiz > 30:
        insights.append({
            "type": "reminder",
            "title": "Time for a Fresh Assessment",
            "message": f"It's been {days_since_last_quiz} days since your last assessment. Your interests and skills may have evolved!",
            "action": "Retake Assessment"
        })
    
    # Chat activity insights
    chat_count = db.query(ChatMessage).join(ChatSession).filter(
        ChatSession.user_id == current_user.id,
        ChatMessage.message_type == "user"
    ).count()
    
    if chat_count == 0:
        insights.append({
            "type": "feature",
            "title": "Try the AI Career Chatbot",
            "message": "Get instant answers to your career questions with our AI-powered chatbot. Ask about specific careers, skills, or academic requirements.",
            "action": "Start Chat"
        })
    
    return {"insights": insights}

@router.get("/compare-attempts/{attempt1_id}/{attempt2_id}")
async def compare_quiz_attempts(
    attempt1_id: int,
    attempt2_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Compare two quiz attempts to show progress"""
    
    attempt1 = db.query(QuizAttempt).filter(
        QuizAttempt.id == attempt1_id,
        QuizAttempt.user_id == current_user.id
    ).first()
    
    attempt2 = db.query(QuizAttempt).filter(
        QuizAttempt.id == attempt2_id,
        QuizAttempt.user_id == current_user.id
    ).first()
    
    if not attempt1 or not attempt2:
        return {"error": "One or both attempts not found"}
    
    comparison = {
        "attempt1": {
            "date": attempt1.attempt_date,
            "total_score": attempt1.total_score,
            "recommended_stream": attempt1.recommended_stream,
            "confidence_score": attempt1.confidence_score,
            "category_scores": attempt1.category_scores or {}
        },
        "attempt2": {
            "date": attempt2.attempt_date,
            "total_score": attempt2.total_score,
            "recommended_stream": attempt2.recommended_stream,
            "confidence_score": attempt2.confidence_score,
            "category_scores": attempt2.category_scores or {}
        },
        "improvements": {},
        "overall_change": attempt2.total_score - attempt1.total_score
    }
    
    # Calculate category improvements
    if attempt1.category_scores and attempt2.category_scores:
        for category in attempt1.category_scores:
            if category in attempt2.category_scores:
                change = attempt2.category_scores[category] - attempt1.category_scores[category]
                comparison["improvements"][category] = {
                    "change": change,
                    "percentage_change": (change / attempt1.category_scores[category]) * 100 if attempt1.category_scores[category] > 0 else 0
                }
    
    return comparison
