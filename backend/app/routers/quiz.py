from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

from app.database.database import get_db
from app.models.models import Question, QuizAttempt, QuizAnswer, User
from app.routers.auth import get_current_active_user

router = APIRouter()

# Pydantic models
class QuestionResponse(BaseModel):
    id: int
    question_text: str
    category: str
    options: Dict[str, str]
    difficulty_level: int

    class Config:
        from_attributes = True

class QuizAnswer(BaseModel):
    question_id: int
    selected_answer: str
    time_spent: Optional[int] = None

class QuizSubmission(BaseModel):
    answers: List[QuizAnswer]
    total_time: int

class QuizResult(BaseModel):
    attempt_id: int
    total_score: float
    category_scores: Dict[str, float]
    recommended_stream: str
    recommended_careers: List[Dict[str, Any]]
    confidence_score: float
    explanations: List[str]

class QuizAttemptResponse(BaseModel):
    id: int
    attempt_date: datetime
    total_score: float
    category_scores: Dict[str, float]
    recommended_stream: Optional[str]
    recommended_careers: Optional[List[Dict[str, Any]]]
    confidence_score: float
    completed: bool
    time_taken: Optional[int]

    class Config:
        from_attributes = True

# Helper functions
def calculate_category_scores(answers: List[QuizAnswer], db: Session) -> Dict[str, float]:
    """Calculate scores for each category based on answers"""
    category_scores = {
        "logical_reasoning": 0,
        "creativity": 0,
        "social_skills": 0,
        "leadership": 0,
        "practical_abilities": 0
    }
    category_counts = {
        "logical_reasoning": 0,
        "creativity": 0,
        "social_skills": 0,
        "leadership": 0,
        "practical_abilities": 0
    }
    
    for answer in answers:
        question = db.query(Question).filter(Question.id == answer.question_id).first()
        if question and question.scoring_weights:
            # Calculate weighted score for each stream
            stream_scores = {}
            for stream, weights in question.scoring_weights.items():
                if answer.selected_answer in weights:
                    stream_scores[stream] = weights[answer.selected_answer]
            
            # Use average stream score as category score
            avg_score = sum(stream_scores.values()) / len(stream_scores) if stream_scores else 0
            category_scores[question.category] += avg_score
            category_counts[question.category] += 1
    
    # Calculate averages
    for category in category_scores:
        if category_counts[category] > 0:
            category_scores[category] = (category_scores[category] / category_counts[category]) * 20  # Scale to 100
        else:
            category_scores[category] = 0
    
    return category_scores

def calculate_stream_scores(answers: List[QuizAnswer], db: Session) -> Dict[str, float]:
    """Calculate total scores for each academic stream"""
    stream_scores = {"Science": 0, "Commerce": 0, "Arts": 0, "Vocational": 0}
    total_questions = len(answers)
    
    for answer in answers:
        question = db.query(Question).filter(Question.id == answer.question_id).first()
        if question and question.scoring_weights:
            for stream in stream_scores:
                if stream in question.scoring_weights and answer.selected_answer in question.scoring_weights[stream]:
                    stream_scores[stream] += question.scoring_weights[stream][answer.selected_answer]
    
    # Normalize scores to percentage
    max_possible_score = total_questions * 5  # Assuming max score per question is 5
    for stream in stream_scores:
        stream_scores[stream] = (stream_scores[stream] / max_possible_score) * 100
    
    return stream_scores

def get_career_recommendations(recommended_stream: str, category_scores: Dict[str, float], db: Session) -> List[Dict[str, Any]]:
    """Get career recommendations based on stream and category scores"""
    from app.models.models import CareerPath
    
    careers = db.query(CareerPath).filter(
        CareerPath.required_stream == recommended_stream,
        CareerPath.is_active == True
    ).all()
    
    recommendations = []
    for career in careers:
        # Calculate match score based on required skills and user's category scores
        match_score = 0
        if career.required_skills:
            skill_categories = {
                "Programming": "logical_reasoning",
                "Problem Solving": "logical_reasoning",
                "Mathematics": "logical_reasoning",
                "Logic": "logical_reasoning",
                "Biology": "logical_reasoning",
                "Chemistry": "logical_reasoning",
                "Creativity": "creativity",
                "Design Software": "creativity",
                "Aesthetics": "creativity",
                "Communication": "social_skills",
                "Empathy": "social_skills",
                "Leadership": "leadership",
                "Time Management": "leadership",
                "Cooking": "practical_abilities",
                "Accounting": "logical_reasoning",
                "Analysis": "logical_reasoning"
            }
            
            relevant_scores = []
            for skill in career.required_skills:
                if skill in skill_categories:
                    category = skill_categories[skill]
                    relevant_scores.append(category_scores.get(category, 0))
            
            if relevant_scores:
                match_score = sum(relevant_scores) / len(relevant_scores)
        
        recommendations.append({
            "name": career.name,
            "description": career.description,
            "required_skills": career.required_skills,
            "salary_range": career.salary_range,
            "growth_prospects": career.growth_prospects,
            "education_requirements": career.education_requirements,
            "work_environment": career.work_environment,
            "match_score": round(match_score, 1)
        })
    
    # Sort by match score
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)
    return recommendations[:5]  # Return top 5

def generate_explanations(category_scores: Dict[str, float], recommended_stream: str) -> List[str]:
    """Generate explanations for the recommendations"""
    explanations = []
    
    # Stream explanation
    explanations.append(f"Based on your assessment, {recommended_stream} stream aligns best with your strengths and interests.")
    
    # Category explanations
    top_categories = sorted(category_scores.items(), key=lambda x: x[1], reverse=True)[:2]
    
    for category, score in top_categories:
        category_name = category.replace("_", " ").title()
        if score >= 80:
            explanations.append(f"Your {category_name} score ({score:.1f}%) indicates exceptional strength in this area.")
        elif score >= 60:
            explanations.append(f"Your {category_name} score ({score:.1f}%) shows good aptitude in this domain.")
    
    # General advice
    if recommended_stream == "Science":
        explanations.append("Consider focusing on subjects like Mathematics, Physics, Chemistry, or Biology based on your interests.")
    elif recommended_stream == "Commerce":
        explanations.append("Commerce stream offers diverse opportunities in business, finance, and entrepreneurship.")
    elif recommended_stream == "Arts":
        explanations.append("Arts stream provides excellent opportunities for creative expression and humanities studies.")
    elif recommended_stream == "Vocational":
        explanations.append("Vocational training offers practical skills and direct entry into specialized careers.")
    
    return explanations

# API Routes
@router.get("/questions", response_model=List[QuestionResponse])
async def get_quiz_questions(
    category: Optional[str] = None,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get quiz questions, optionally filtered by category"""
    query = db.query(Question).filter(Question.is_active == True)
    
    if category:
        query = query.filter(Question.category == category)
    
    questions = query.limit(limit).all()
    
    if not questions:
        raise HTTPException(status_code=404, detail="No questions found")
    
    return questions

@router.get("/categories")
async def get_quiz_categories(db: Session = Depends(get_db)):
    """Get all quiz categories"""
    categories = db.query(Question.category).distinct().all()
    return [{"name": cat[0], "display_name": cat[0].replace("_", " ").title()} for cat in categories]

@router.post("/submit", response_model=QuizResult)
async def submit_quiz(
    submission: QuizSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Submit quiz answers and get recommendations"""
    
    # Calculate scores
    category_scores = calculate_category_scores(submission.answers, db)
    stream_scores = calculate_stream_scores(submission.answers, db)
    
    # Determine recommended stream
    recommended_stream = max(stream_scores, key=stream_scores.get)
    confidence_score = stream_scores[recommended_stream]
    
    # Get career recommendations
    career_recommendations = get_career_recommendations(recommended_stream, category_scores, db)
    
    # Generate explanations
    explanations = generate_explanations(category_scores, recommended_stream)
    
    # Create quiz attempt record
    quiz_attempt = QuizAttempt(
        user_id=current_user.id,
        total_score=sum(category_scores.values()) / len(category_scores),
        category_scores=category_scores,
        recommended_stream=recommended_stream,
        recommended_careers=career_recommendations,
        confidence_score=confidence_score,
        completed=True,
        time_taken=submission.total_time
    )
    
    db.add(quiz_attempt)
    db.commit()
    db.refresh(quiz_attempt)
    
    # Save individual answers
    for answer in submission.answers:
        quiz_answer = QuizAnswer(
            quiz_attempt_id=quiz_attempt.id,
            question_id=answer.question_id,
            selected_answer=answer.selected_answer,
            time_spent=answer.time_spent,
            score=0  # Calculate individual score if needed
        )
        db.add(quiz_answer)
    
    db.commit()
    
    return QuizResult(
        attempt_id=quiz_attempt.id,
        total_score=quiz_attempt.total_score,
        category_scores=category_scores,
        recommended_stream=recommended_stream,
        recommended_careers=career_recommendations,
        confidence_score=confidence_score,
        explanations=explanations
    )

@router.get("/attempts", response_model=List[QuizAttemptResponse])
async def get_user_attempts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get all quiz attempts for the current user"""
    attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.completed == True
    ).order_by(QuizAttempt.attempt_date.desc()).all()
    
    return attempts

@router.get("/attempts/{attempt_id}", response_model=QuizAttemptResponse)
async def get_attempt_details(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get details of a specific quiz attempt"""
    attempt = db.query(QuizAttempt).filter(
        QuizAttempt.id == attempt_id,
        QuizAttempt.user_id == current_user.id
    ).first()
    
    if not attempt:
        raise HTTPException(status_code=404, detail="Quiz attempt not found")
    
    return attempt

@router.delete("/attempts/{attempt_id}")
async def delete_attempt(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a quiz attempt"""
    attempt = db.query(QuizAttempt).filter(
        QuizAttempt.id == attempt_id,
        QuizAttempt.user_id == current_user.id
    ).first()
    
    if not attempt:
        raise HTTPException(status_code=404, detail="Quiz attempt not found")
    
    # Delete associated answers first
    db.query(QuizAnswer).filter(QuizAnswer.quiz_attempt_id == attempt_id).delete()
    
    # Delete the attempt
    db.delete(attempt)
    db.commit()
    
    return {"message": "Quiz attempt deleted successfully"}
