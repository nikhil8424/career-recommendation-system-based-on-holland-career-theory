from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Dict, List, Any, Optional

from app.database.database import get_db
from app.models.models import User, CareerPath, LearningResource
from app.routers.auth import get_current_active_user
from app.ai.recommendation_engine import recommendation_engine

router = APIRouter()

# Pydantic models
class CategoryScores(BaseModel):
    logical_reasoning: float
    creativity: float
    social_skills: float
    leadership: float
    practical_abilities: float

class RecommendationRequest(BaseModel):
    category_scores: CategoryScores

class StreamRecommendation(BaseModel):
    recommended_stream: str
    confidence_score: float
    stream_scores: Dict[str, float]
    rule_based_scores: Dict[str, float]
    ml_based_scores: Dict[str, float]
    category_analysis: Dict[str, str]
    advice: List[str]

class CareerRecommendation(BaseModel):
    name: str
    description: str
    required_skills: List[str]
    salary_range: Optional[str]
    growth_prospects: Optional[str]
    education_requirements: Optional[str]
    work_environment: Optional[str]
    match_score: float

class DetailedRecommendation(BaseModel):
    stream_recommendation: StreamRecommendation
    career_options: List[CareerRecommendation]
    learning_resources: List[Dict[str, Any]]
    next_steps: List[str]

# API Routes
@router.post("/analyze", response_model=StreamRecommendation)
async def analyze_scores(
    request: RecommendationRequest,
    current_user: User = Depends(get_current_active_user)
):
    """Analyze category scores and provide stream recommendations"""
    
    category_scores_dict = request.category_scores.dict()
    
    # Get AI recommendation
    recommendation = recommendation_engine.hybrid_recommendation(category_scores_dict)
    
    # Get stream-specific advice
    advice = recommendation_engine.get_stream_specific_advice(
        recommendation["recommended_stream"], 
        category_scores_dict
    )
    
    return StreamRecommendation(
        recommended_stream=recommendation["recommended_stream"],
        confidence_score=recommendation["confidence_score"],
        stream_scores=recommendation["stream_scores"],
        rule_based_scores=recommendation["rule_based_scores"],
        ml_based_scores=recommendation["ml_based_scores"],
        category_analysis=recommendation["category_analysis"],
        advice=advice
    )

@router.post("/detailed", response_model=DetailedRecommendation)
async def get_detailed_recommendations(
    request: RecommendationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get comprehensive recommendations including careers and resources"""
    
    category_scores_dict = request.category_scores.dict()
    
    # Get AI recommendation
    ai_recommendation = recommendation_engine.hybrid_recommendation(category_scores_dict)
    recommended_stream = ai_recommendation["recommended_stream"]
    
    # Get stream-specific advice
    advice = recommendation_engine.get_stream_specific_advice(
        recommended_stream, 
        category_scores_dict
    )
    
    # Create stream recommendation object
    stream_recommendation = StreamRecommendation(
        recommended_stream=recommended_stream,
        confidence_score=ai_recommendation["confidence_score"],
        stream_scores=ai_recommendation["stream_scores"],
        rule_based_scores=ai_recommendation["rule_based_scores"],
        ml_based_scores=ai_recommendation["ml_based_scores"],
        category_analysis=ai_recommendation["category_analysis"],
        advice=advice
    )
    
    # Get career recommendations
    careers = db.query(CareerPath).filter(
        CareerPath.required_stream == recommended_stream,
        CareerPath.is_active == True
    ).all()
    
    career_recommendations = []
    for career in careers:
        # Calculate match score based on required skills and category scores
        match_score = calculate_career_match_score(career, category_scores_dict)
        
        career_recommendations.append(CareerRecommendation(
            name=career.name,
            description=career.description,
            required_skills=career.required_skills or [],
            salary_range=career.salary_range,
            growth_prospects=career.growth_prospects,
            education_requirements=career.education_requirements,
            work_environment=career.work_environment,
            match_score=match_score
        ))
    
    # Sort by match score
    career_recommendations.sort(key=lambda x: x.match_score, reverse=True)
    
    # Get learning resources
    resources = get_learning_resources_for_stream(db, recommended_stream, category_scores_dict)
    
    # Generate next steps
    next_steps = generate_next_steps(recommended_stream, ai_recommendation["confidence_score"])
    
    return DetailedRecommendation(
        stream_recommendation=stream_recommendation,
        career_options=career_recommendations[:8],  # Top 8 careers
        learning_resources=resources[:10],  # Top 10 resources
        next_steps=next_steps
    )

@router.get("/streams")
async def get_stream_information():
    """Get information about all academic streams"""
    stream_info = {
        "Science": {
            "name": "Science",
            "description": "Focus on scientific subjects like Physics, Chemistry, Mathematics, and Biology",
            "subjects": ["Mathematics", "Physics", "Chemistry", "Biology", "Computer Science"],
            "career_areas": ["Engineering", "Medicine", "Research", "Technology", "Biotechnology"],
            "best_for": ["Analytical thinkers", "Problem solvers", "Research-oriented students"],
            "requirements": "Strong foundation in Mathematics and Sciences"
        },
        "Commerce": {
            "name": "Commerce",
            "description": "Study of trade, business, and financial activities",
            "subjects": ["Accountancy", "Business Studies", "Economics", "Mathematics", "English"],
            "career_areas": ["Banking", "Finance", "Business Management", "Entrepreneurship", "Marketing"],
            "best_for": ["Business-minded students", "Future entrepreneurs", "Social leaders"],
            "requirements": "Good communication skills and numerical ability"
        },
        "Arts": {
            "name": "Arts/Humanities",
            "description": "Study of human society, culture, and creative expression",
            "subjects": ["History", "Geography", "Political Science", "Psychology", "Literature", "Fine Arts"],
            "career_areas": ["Civil Services", "Media", "Teaching", "Design", "Psychology", "Law"],
            "best_for": ["Creative individuals", "Critical thinkers", "Future civil servants"],
            "requirements": "Good communication and analytical skills"
        },
        "Vocational": {
            "name": "Vocational Training",
            "description": "Practical skills and hands-on training for specific trades",
            "subjects": ["Technical subjects", "Practical training", "Industry-specific skills"],
            "career_areas": ["Technical trades", "Hospitality", "Automotive", "Construction", "Healthcare support"],
            "best_for": ["Hands-on learners", "Practical thinkers", "Quick career starters"],
            "requirements": "Interest in practical work and specific skills"
        }
    }
    return stream_info

@router.get("/careers/{stream}")
async def get_careers_by_stream(
    stream: str,
    db: Session = Depends(get_db)
):
    """Get all career options for a specific stream"""
    careers = db.query(CareerPath).filter(
        CareerPath.required_stream == stream,
        CareerPath.is_active == True
    ).all()
    
    if not careers:
        raise HTTPException(status_code=404, detail=f"No careers found for {stream} stream")
    
    return [
        {
            "id": career.id,
            "name": career.name,
            "description": career.description,
            "required_skills": career.required_skills,
            "salary_range": career.salary_range,
            "growth_prospects": career.growth_prospects,
            "education_requirements": career.education_requirements,
            "work_environment": career.work_environment,
            "related_subjects": career.related_subjects,
            "personality_traits": career.personality_traits
        }
        for career in careers
    ]

# Helper functions
def calculate_career_match_score(career: CareerPath, category_scores: Dict[str, float]) -> float:
    """Calculate how well a career matches the user's scores"""
    if not career.required_skills:
        return 50.0  # Default score if no skills specified
    
    # Skill to category mapping
    skill_categories = {
        "Programming": "logical_reasoning",
        "Problem Solving": "logical_reasoning",
        "Mathematics": "logical_reasoning",
        "Logic": "logical_reasoning",
        "Biology": "logical_reasoning",
        "Chemistry": "logical_reasoning",
        "Physics": "logical_reasoning",
        "Creativity": "creativity",
        "Design Software": "creativity",
        "Aesthetics": "creativity",
        "Art": "creativity",
        "Communication": "social_skills",
        "Empathy": "social_skills",
        "Teamwork": "social_skills",
        "Leadership": "leadership",
        "Management": "leadership",
        "Time Management": "leadership",
        "Cooking": "practical_abilities",
        "Technical Skills": "practical_abilities",
        "Hands-on": "practical_abilities",
        "Accounting": "logical_reasoning",
        "Analysis": "logical_reasoning"
    }
    
    relevant_scores = []
    for skill in career.required_skills:
        for skill_key, category in skill_categories.items():
            if skill_key.lower() in skill.lower():
                relevant_scores.append(category_scores.get(category, 0))
                break
    
    if relevant_scores:
        return round(sum(relevant_scores) / len(relevant_scores), 1)
    else:
        # If no direct skill matches, use overall average
        return round(sum(category_scores.values()) / len(category_scores), 1)

def get_learning_resources_for_stream(db: Session, stream: str, category_scores: Dict[str, float]) -> List[Dict[str, Any]]:
    """Get relevant learning resources for the recommended stream"""
    # Get resources for the stream
    resources = db.query(LearningResource).filter(
        LearningResource.target_stream == stream,
        LearningResource.is_active == True
    ).all()
    
    # Also get resources for improving weak categories
    weak_categories = [cat for cat, score in category_scores.items() if score < 60]
    
    if weak_categories:
        additional_resources = db.query(LearningResource).filter(
            LearningResource.skill_category.in_(weak_categories),
            LearningResource.is_active == True
        ).limit(5).all()
        resources.extend(additional_resources)
    
    # Convert to dict format
    resource_list = []
    for resource in resources:
        resource_list.append({
            "id": resource.id,
            "title": resource.title,
            "description": resource.description,
            "resource_type": resource.resource_type,
            "url": resource.url,
            "provider": resource.provider,
            "skill_category": resource.skill_category,
            "difficulty_level": resource.difficulty_level,
            "duration": resource.duration,
            "cost": resource.cost,
            "rating": resource.rating
        })
    
    return resource_list

def generate_next_steps(recommended_stream: str, confidence_score: float) -> List[str]:
    """Generate personalized next steps based on recommendations"""
    next_steps = []
    
    # Confidence-based advice
    if confidence_score >= 80:
        next_steps.append("🎯 Your assessment shows a strong match for this stream. You can proceed with confidence!")
    elif confidence_score >= 60:
        next_steps.append("✅ This stream is a good fit for you. Consider exploring it further.")
    else:
        next_steps.append("🤔 Take time to research multiple streams as your interests span across different areas.")
    
    # Stream-specific next steps
    if recommended_stream == "Science":
        next_steps.extend([
            "📚 Focus on strengthening your Math and Science fundamentals",
            "🔬 Explore science museums, laboratories, and online experiments",
            "💻 Consider learning programming if interested in computer science",
            "🎓 Research entrance exams like JEE, NEET, or BITSAT"
        ])
    elif recommended_stream == "Commerce":
        next_steps.extend([
            "💼 Start following business news and economic trends",
            "📊 Learn basic accounting and financial concepts",
            "🗣️ Develop your communication and presentation skills",
            "🎯 Explore internships or part-time work in business environments"
        ])
    elif recommended_stream == "Arts":
        next_steps.extend([
            "🎨 Explore different creative mediums and find your passion",
            "📖 Read extensively across literature, history, and current affairs",
            "🎭 Participate in cultural activities, debates, and artistic events",
            "✍️ Start a blog or journal to improve your writing skills"
        ])
    elif recommended_stream == "Vocational":
        next_steps.extend([
            "🔧 Identify specific trades or skills you're passionate about",
            "👥 Connect with professionals in your areas of interest",
            "🏭 Visit training institutes and workshops in your field",
            "📋 Research certification programs and skill development courses"
        ])
    
    # General advice
    next_steps.extend([
        "👨‍👩‍👧‍👦 Discuss your results with family, teachers, and career counselors",
        "📅 Create a study plan and timeline for your chosen path",
        "🎯 Set short-term and long-term academic goals"
    ])
    
    return next_steps
