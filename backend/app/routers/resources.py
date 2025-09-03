from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional

from app.database.database import get_db
from app.models.models import LearningResource, User
from app.routers.auth import get_current_active_user

router = APIRouter()

# Pydantic models
class LearningResourceResponse(BaseModel):
    id: int
    title: str
    description: str
    resource_type: str
    url: Optional[str]
    provider: Optional[str]
    skill_category: str
    difficulty_level: str
    duration: Optional[str]
    cost: str
    rating: Optional[float]
    target_stream: Optional[str]

    class Config:
        from_attributes = True

class ResourceFilter(BaseModel):
    skill_category: Optional[str] = None
    difficulty_level: Optional[str] = None
    resource_type: Optional[str] = None
    target_stream: Optional[str] = None
    cost: Optional[str] = None

# API Routes
@router.get("/", response_model=List[LearningResourceResponse])
async def get_learning_resources(
    skill_category: Optional[str] = Query(None, description="Filter by skill category"),
    difficulty_level: Optional[str] = Query(None, description="Filter by difficulty level"),
    resource_type: Optional[str] = Query(None, description="Filter by resource type"),
    target_stream: Optional[str] = Query(None, description="Filter by target stream"),
    cost: Optional[str] = Query(None, description="Filter by cost (free/paid)"),
    limit: int = Query(50, description="Maximum number of resources to return"),
    offset: int = Query(0, description="Number of resources to skip"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get learning resources with optional filters"""
    
    query = db.query(LearningResource).filter(LearningResource.is_active == True)
    
    # Apply filters
    if skill_category:
        query = query.filter(LearningResource.skill_category == skill_category)
    if difficulty_level:
        query = query.filter(LearningResource.difficulty_level == difficulty_level)
    if resource_type:
        query = query.filter(LearningResource.resource_type == resource_type)
    if target_stream:
        query = query.filter(LearningResource.target_stream == target_stream)
    if cost:
        query = query.filter(LearningResource.cost == cost)
    
    # Apply pagination and ordering
    resources = query.order_by(LearningResource.rating.desc().nullslast()) \
                     .offset(offset) \
                     .limit(limit) \
                     .all()
    
    return resources

@router.get("/categories")
async def get_resource_categories(db: Session = Depends(get_db)):
    """Get all available resource categories"""
    
    categories = db.query(LearningResource.skill_category) \
                   .distinct() \
                   .filter(LearningResource.is_active == True) \
                   .all()
    
    category_list = [
        {
            "name": cat[0],
            "display_name": cat[0].replace("_", " ").title(),
            "description": get_category_description(cat[0])
        }
        for cat in categories
    ]
    
    return {"categories": category_list}

@router.get("/types")
async def get_resource_types(db: Session = Depends(get_db)):
    """Get all available resource types"""
    
    types = db.query(LearningResource.resource_type) \
              .distinct() \
              .filter(LearningResource.is_active == True) \
              .all()
    
    type_list = [
        {
            "name": type_[0],
            "display_name": type_[0].replace("_", " ").title(),
            "icon": get_type_icon(type_[0])
        }
        for type_ in types
    ]
    
    return {"types": type_list}

@router.get("/streams/{stream}")
async def get_resources_by_stream(
    stream: str,
    limit: int = Query(20, description="Maximum number of resources to return"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get learning resources for a specific academic stream"""
    
    resources = db.query(LearningResource) \
                  .filter(
                      LearningResource.target_stream == stream,
                      LearningResource.is_active == True
                  ) \
                  .order_by(LearningResource.rating.desc().nullslast()) \
                  .limit(limit) \
                  .all()
    
    if not resources:
        # Get general resources that might be relevant
        resources = db.query(LearningResource) \
                      .filter(
                          LearningResource.target_stream.is_(None),
                          LearningResource.is_active == True
                      ) \
                      .limit(limit // 2) \
                      .all()
    
    return {
        "stream": stream,
        "resources": [
            {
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
            }
            for resource in resources
        ]
    }

@router.get("/recommended")
async def get_recommended_resources(
    category_scores: Optional[str] = Query(None, description="JSON string of category scores"),
    recommended_stream: Optional[str] = Query(None, description="Recommended academic stream"),
    limit: int = Query(15, description="Maximum number of resources to return"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get personalized resource recommendations based on user's assessment results"""
    
    recommendations = []
    
    # Get resources for recommended stream
    if recommended_stream:
        stream_resources = db.query(LearningResource) \
                             .filter(
                                 LearningResource.target_stream == recommended_stream,
                                 LearningResource.is_active == True
                             ) \
                             .order_by(LearningResource.rating.desc().nullslast()) \
                             .limit(8) \
                             .all()
        recommendations.extend(stream_resources)
    
    # Get resources for improvement areas
    if category_scores:
        try:
            import json
            scores = json.loads(category_scores)
            
            # Find categories where user scored below 60%
            weak_categories = [cat for cat, score in scores.items() if score < 60]
            
            if weak_categories:
                improvement_resources = db.query(LearningResource) \
                                          .filter(
                                              LearningResource.skill_category.in_(weak_categories),
                                              LearningResource.is_active == True
                                          ) \
                                          .order_by(LearningResource.rating.desc().nullslast()) \
                                          .limit(7) \
                                          .all()
                recommendations.extend(improvement_resources)
        except (json.JSONDecodeError, TypeError):
            pass
    
    # Remove duplicates while preserving order
    seen = set()
    unique_recommendations = []
    for resource in recommendations:
        if resource.id not in seen:
            seen.add(resource.id)
            unique_recommendations.append(resource)
    
    # Limit results
    unique_recommendations = unique_recommendations[:limit]
    
    return {
        "recommended_resources": [
            {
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
                "rating": resource.rating,
                "target_stream": resource.target_stream,
                "recommendation_reason": get_recommendation_reason(resource, recommended_stream, category_scores)
            }
            for resource in unique_recommendations
        ]
    }

@router.get("/{resource_id}", response_model=LearningResourceResponse)
async def get_resource_details(
    resource_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get detailed information about a specific learning resource"""
    
    resource = db.query(LearningResource) \
                  .filter(
                      LearningResource.id == resource_id,
                      LearningResource.is_active == True
                  ) \
                  .first()
    
    if not resource:
        raise HTTPException(status_code=404, detail="Learning resource not found")
    
    return resource

@router.get("/search/{query}")
async def search_resources(
    query: str,
    limit: int = Query(20, description="Maximum number of resources to return"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Search learning resources by title or description"""
    
    resources = db.query(LearningResource) \
                  .filter(
                      LearningResource.is_active == True,
                      (LearningResource.title.ilike(f"%{query}%") | 
                       LearningResource.description.ilike(f"%{query}%"))
                  ) \
                  .order_by(LearningResource.rating.desc().nullslast()) \
                  .limit(limit) \
                  .all()
    
    return {
        "query": query,
        "results": [
            {
                "id": resource.id,
                "title": resource.title,
                "description": resource.description,
                "resource_type": resource.resource_type,
                "url": resource.url,
                "provider": resource.provider,
                "skill_category": resource.skill_category,
                "difficulty_level": resource.difficulty_level,
                "cost": resource.cost,
                "rating": resource.rating
            }
            for resource in resources
        ]
    }

# Helper functions
def get_category_description(category: str) -> str:
    """Get description for a skill category"""
    descriptions = {
        "logical_reasoning": "Resources to improve analytical and logical thinking skills",
        "creativity": "Resources to enhance creative thinking and artistic expression",
        "social_skills": "Resources to develop communication and interpersonal skills",
        "leadership": "Resources to build leadership and management capabilities",
        "practical_abilities": "Resources for hands-on learning and practical skills"
    }
    return descriptions.get(category, "Educational resources for skill development")

def get_type_icon(resource_type: str) -> str:
    """Get icon for a resource type"""
    icons = {
        "course": "📚",
        "video": "🎥",
        "book": "📖",
        "website": "🌐",
        "tutorial": "🎯",
        "practice": "💡"
    }
    return icons.get(resource_type, "📋")

def get_recommendation_reason(resource, recommended_stream, category_scores):
    """Generate reason why this resource is recommended"""
    if resource.target_stream == recommended_stream:
        return f"Recommended for {recommended_stream} stream students"
    
    if category_scores:
        try:
            import json
            scores = json.loads(category_scores)
            if resource.skill_category in scores and scores[resource.skill_category] < 60:
                return f"Helps improve {resource.skill_category.replace('_', ' ').title()}"
        except:
            pass
    
    return "Popular resource for skill development"
