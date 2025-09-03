import sqlite3
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL - defaults to SQLite for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./career_guidance.db")

# Create SQLAlchemy engine
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """Create all database tables"""
    from app.models.models import Base
    Base.metadata.create_all(bind=engine)
    
    # Seed initial data
    seed_initial_data()
    
    print("✅ Database tables created successfully!")

def seed_initial_data():
    """Seed the database with initial questions, career paths, and resources"""
    db = SessionLocal()
    try:
        from app.models.models import Question, CareerPath, LearningResource, RecommendationRule
        
        # Check if data already exists
        if db.query(Question).first():
            return
        
        # Seed Quiz Questions
        questions_data = [
            # Logical Reasoning Questions
            {
                "question_text": "You enjoy solving complex mathematical problems and puzzles in your free time.",
                "category": "logical_reasoning",
                "options": {
                    "A": "Strongly Agree",
                    "B": "Agree",
                    "C": "Neutral",
                    "D": "Disagree",
                    "E": "Strongly Disagree"
                },
                "scoring_weights": {
                    "Science": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 2, "B": 2, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 2, "B": 2, "C": 2, "D": 1, "E": 0}
                }
            },
            {
                "question_text": "When faced with a problem, you prefer to analyze it step by step using logical reasoning.",
                "category": "logical_reasoning",
                "options": {
                    "A": "Always",
                    "B": "Often",
                    "C": "Sometimes",
                    "D": "Rarely",
                    "E": "Never"
                },
                "scoring_weights": {
                    "Science": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0}
                }
            },
            
            # Creativity Questions
            {
                "question_text": "You often come up with creative solutions that others haven't thought of.",
                "category": "creativity",
                "options": {
                    "A": "Strongly Agree",
                    "B": "Agree",
                    "C": "Neutral",
                    "D": "Disagree",
                    "E": "Strongly Disagree"
                },
                "scoring_weights": {
                    "Science": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0}
                }
            },
            {
                "question_text": "You enjoy activities like drawing, writing, music, or other forms of artistic expression.",
                "category": "creativity",
                "options": {
                    "A": "Love them",
                    "B": "Enjoy them",
                    "C": "Neutral",
                    "D": "Dislike them",
                    "E": "Avoid them"
                },
                "scoring_weights": {
                    "Science": {"A": 2, "B": 2, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0}
                }
            },
            
            # Social Skills Questions
            {
                "question_text": "You feel comfortable speaking in front of groups and presenting your ideas.",
                "category": "social_skills",
                "options": {
                    "A": "Very comfortable",
                    "B": "Comfortable",
                    "C": "Somewhat comfortable",
                    "D": "Uncomfortable",
                    "E": "Very uncomfortable"
                },
                "scoring_weights": {
                    "Science": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0}
                }
            },
            {
                "question_text": "You enjoy working in teams and collaborating with others on projects.",
                "category": "social_skills",
                "options": {
                    "A": "Strongly Agree",
                    "B": "Agree",
                    "C": "Neutral",
                    "D": "Disagree",
                    "E": "Strongly Disagree"
                },
                "scoring_weights": {
                    "Science": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0}
                }
            },
            
            # Leadership Questions
            {
                "question_text": "Others often look to you for guidance and decision-making in group situations.",
                "category": "leadership",
                "options": {
                    "A": "Always",
                    "B": "Often",
                    "C": "Sometimes",
                    "D": "Rarely",
                    "E": "Never"
                },
                "scoring_weights": {
                    "Science": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Vocational": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0}
                }
            },
            
            # Practical Abilities Questions
            {
                "question_text": "You prefer hands-on activities and learning by doing rather than just reading about concepts.",
                "category": "practical_abilities",
                "options": {
                    "A": "Strongly prefer",
                    "B": "Prefer",
                    "C": "No preference",
                    "D": "Prefer reading",
                    "E": "Strongly prefer reading"
                },
                "scoring_weights": {
                    "Science": {"A": 4, "B": 4, "C": 2, "D": 1, "E": 0},
                    "Commerce": {"A": 3, "B": 3, "C": 2, "D": 1, "E": 0},
                    "Arts": {"A": 3, "B": 3, "C": 2, "D": 2, "E": 1},
                    "Vocational": {"A": 5, "B": 4, "C": 2, "D": 1, "E": 0}
                }
            }
        ]
        
        for q_data in questions_data:
            question = Question(**q_data)
            db.add(question)
        
        # Seed Career Paths
        career_paths_data = [
            {
                "name": "Software Engineer",
                "description": "Design and develop software applications and systems",
                "required_stream": "Science",
                "required_skills": ["Programming", "Problem Solving", "Mathematics", "Logic"],
                "salary_range": "₹6-25 LPA",
                "growth_prospects": "Excellent - High demand in tech industry",
                "education_requirements": "B.Tech/B.E in Computer Science or related field",
                "work_environment": "Office-based or remote, collaborative team environment",
                "related_subjects": ["Mathematics", "Physics", "Computer Science"],
                "personality_traits": ["Analytical", "Creative", "Detail-oriented", "Problem-solver"]
            },
            {
                "name": "Doctor",
                "description": "Diagnose and treat patients, promote health and wellness",
                "required_stream": "Science",
                "required_skills": ["Biology", "Chemistry", "Empathy", "Communication"],
                "salary_range": "₹8-50 LPA",
                "growth_prospects": "Very Good - Essential profession with job security",
                "education_requirements": "MBBS followed by specialization",
                "work_environment": "Hospitals, clinics, high-pressure situations",
                "related_subjects": ["Biology", "Chemistry", "Physics"],
                "personality_traits": ["Compassionate", "Dedicated", "Strong communicator", "Patient"]
            },
            {
                "name": "Chartered Accountant",
                "description": "Handle financial planning, auditing, and taxation for businesses",
                "required_stream": "Commerce",
                "required_skills": ["Mathematics", "Accounting", "Analysis", "Communication"],
                "salary_range": "₹7-30 LPA",
                "growth_prospects": "Very Good - Always in demand across industries",
                "education_requirements": "CA course after 12th Commerce",
                "work_environment": "Corporate offices, client meetings, deadline-driven",
                "related_subjects": ["Accountancy", "Business Studies", "Economics", "Mathematics"],
                "personality_traits": ["Analytical", "Detail-oriented", "Ethical", "Organized"]
            },
            {
                "name": "Graphic Designer",
                "description": "Create visual content for digital and print media",
                "required_stream": "Arts",
                "required_skills": ["Creativity", "Design Software", "Communication", "Aesthetics"],
                "salary_range": "₹3-15 LPA",
                "growth_prospects": "Good - Growing digital media industry",
                "education_requirements": "Bachelor's in Fine Arts, Design, or related field",
                "work_environment": "Creative studios, advertising agencies, freelance",
                "related_subjects": ["Fine Arts", "Computer Science", "English"],
                "personality_traits": ["Creative", "Visual thinker", "Detail-oriented", "Adaptable"]
            },
            {
                "name": "Chef",
                "description": "Prepare and present food in restaurants and hospitality industry",
                "required_stream": "Vocational",
                "required_skills": ["Cooking", "Creativity", "Time Management", "Leadership"],
                "salary_range": "₹3-20 LPA",
                "growth_prospects": "Good - Growing hospitality and food industry",
                "education_requirements": "Culinary arts diploma or hotel management degree",
                "work_environment": "Kitchens, restaurants, high-pressure, creative",
                "related_subjects": ["Home Science", "Chemistry", "Business Studies"],
                "personality_traits": ["Creative", "Passionate", "Leadership", "Stress-resistant"]
            }
        ]
        
        for cp_data in career_paths_data:
            career_path = CareerPath(**cp_data)
            db.add(career_path)
        
        # Seed Learning Resources
        resources_data = [
            {
                "title": "Khan Academy - Mathematics",
                "description": "Free online mathematics courses covering algebra, calculus, and more",
                "resource_type": "course",
                "url": "https://www.khanacademy.org/math",
                "provider": "Khan Academy",
                "skill_category": "logical_reasoning",
                "difficulty_level": "beginner",
                "duration": "Self-paced",
                "cost": "free",
                "rating": 4.8,
                "target_stream": "Science"
            },
            {
                "title": "Coursera - Introduction to Programming",
                "description": "Learn the basics of programming with Python",
                "resource_type": "course",
                "url": "https://www.coursera.org/learn/python",
                "provider": "Coursera",
                "skill_category": "logical_reasoning",
                "difficulty_level": "beginner",
                "duration": "6 weeks",
                "cost": "free",
                "rating": 4.6,
                "target_stream": "Science"
            },
            {
                "title": "Adobe Creative Suite Tutorials",
                "description": "Learn graphic design and creative software",
                "resource_type": "video",
                "url": "https://helpx.adobe.com/",
                "provider": "Adobe",
                "skill_category": "creativity",
                "difficulty_level": "intermediate",
                "duration": "Various",
                "cost": "free",
                "rating": 4.5,
                "target_stream": "Arts"
            }
        ]
        
        for res_data in resources_data:
            resource = LearningResource(**res_data)
            db.add(resource)
        
        # Seed Recommendation Rules
        rules_data = [
            {
                "rule_name": "High Logical Reasoning - Science",
                "conditions": {"logical_reasoning": {"min": 80}},
                "recommended_stream": "Science",
                "weight": 0.4,
                "description": "Students with high logical reasoning scores are well-suited for Science stream"
            },
            {
                "rule_name": "High Creativity - Arts",
                "conditions": {"creativity": {"min": 75}},
                "recommended_stream": "Arts",
                "weight": 0.4,
                "description": "Students with high creativity scores should consider Arts stream"
            },
            {
                "rule_name": "High Social Skills - Commerce",
                "conditions": {"social_skills": {"min": 75}, "leadership": {"min": 70}},
                "recommended_stream": "Commerce",
                "weight": 0.3,
                "description": "Students with strong social and leadership skills are good for Commerce"
            }
        ]
        
        for rule_data in rules_data:
            rule = RecommendationRule(**rule_data)
            db.add(rule)
        
        db.commit()
        print("✅ Initial data seeded successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()
