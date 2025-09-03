import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Tuple, Any
import joblib
import os
from datetime import datetime

class CareerRecommendationEngine:
    """AI-powered career recommendation engine combining rule-based and ML approaches"""
    
    def __init__(self):
        self.ml_model = None
        self.scaler = None
        self.is_trained = False
        self.model_path = "app/ai/models/"
        self.ensure_model_directory()
    
    def ensure_model_directory(self):
        """Create model directory if it doesn't exist"""
        os.makedirs(self.model_path, exist_ok=True)
    
    def rule_based_recommendation(self, category_scores: Dict[str, float]) -> Dict[str, float]:
        """
        Rule-based recommendation system using predefined rules
        Returns stream scores based on category performance
        """
        stream_scores = {"Science": 0, "Commerce": 0, "Arts": 0, "Vocational": 0}
        
        # Extract scores
        logical = category_scores.get("logical_reasoning", 0)
        creativity = category_scores.get("creativity", 0)
        social = category_scores.get("social_skills", 0)
        leadership = category_scores.get("leadership", 0)
        practical = category_scores.get("practical_abilities", 0)
        
        # Rule-based scoring
        # Science stream rules
        if logical >= 80:
            stream_scores["Science"] += 40
        elif logical >= 60:
            stream_scores["Science"] += 25
        elif logical >= 40:
            stream_scores["Science"] += 15
        
        if practical >= 70:
            stream_scores["Science"] += 20
        
        # Commerce stream rules
        if social >= 75 and leadership >= 70:
            stream_scores["Commerce"] += 35
        elif social >= 60:
            stream_scores["Commerce"] += 20
        
        if logical >= 60:
            stream_scores["Commerce"] += 15
        
        if leadership >= 80:
            stream_scores["Commerce"] += 20
        
        # Arts stream rules
        if creativity >= 80:
            stream_scores["Arts"] += 40
        elif creativity >= 60:
            stream_scores["Arts"] += 25
        
        if social >= 70:
            stream_scores["Arts"] += 15
        
        # Vocational stream rules
        if practical >= 80:
            stream_scores["Vocational"] += 35
        elif practical >= 60:
            stream_scores["Vocational"] += 20
        
        if leadership >= 70:
            stream_scores["Vocational"] += 15
        
        # Balance scoring - everyone gets some base score
        for stream in stream_scores:
            stream_scores[stream] += 10
        
        return stream_scores
    
    def create_synthetic_training_data(self, n_samples: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create synthetic training data for ML model
        In a real-world scenario, this would be replaced with actual historical data
        """
        np.random.seed(42)
        
        data = []
        labels = []
        
        for _ in range(n_samples):
            # Generate random scores with some realistic patterns
            logical = np.random.normal(65, 20)
            creativity = np.random.normal(60, 25)
            social = np.random.normal(55, 20)
            leadership = np.random.normal(50, 22)
            practical = np.random.normal(58, 20)
            
            # Clip to valid range
            logical = max(0, min(100, logical))
            creativity = max(0, min(100, creativity))
            social = max(0, min(100, social))
            leadership = max(0, min(100, leadership))
            practical = max(0, min(100, practical))
            
            # Determine label based on dominant traits (with some noise)
            scores = [logical, creativity, social, leadership, practical]
            
            if logical > 75 and practical > 60:
                label = 0  # Science
            elif social > 70 and leadership > 65:
                label = 1  # Commerce
            elif creativity > 70:
                label = 2  # Arts
            elif practical > 75:
                label = 3  # Vocational
            else:
                # Random assignment for edge cases
                weights = [logical/100, (social+leadership)/200, creativity/100, practical/100]
                label = np.argmax(weights)
            
            data.append([logical, creativity, social, leadership, practical])
            labels.append(label)
        
        return np.array(data), np.array(labels)
    
    def train_ml_model(self):
        """Train the machine learning model for recommendations"""
        print("🤖 Training ML recommendation model...")
        
        # Create synthetic training data
        X, y = self.create_synthetic_training_data(2000)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train Random Forest model
        self.ml_model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced'
        )
        
        self.ml_model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        train_accuracy = self.ml_model.score(X_train_scaled, y_train)
        test_accuracy = self.ml_model.score(X_test_scaled, y_test)
        
        print(f"✅ ML Model trained successfully!")
        print(f"📊 Train Accuracy: {train_accuracy:.3f}, Test Accuracy: {test_accuracy:.3f}")
        
        # Save model
        self.save_model()
        self.is_trained = True
    
    def save_model(self):
        """Save trained model and scaler"""
        if self.ml_model and self.scaler:
            joblib.dump(self.ml_model, f"{self.model_path}recommendation_model.pkl")
            joblib.dump(self.scaler, f"{self.model_path}scaler.pkl")
            print("💾 Model saved successfully!")
    
    def load_model(self):
        """Load pre-trained model and scaler"""
        try:
            model_file = f"{self.model_path}recommendation_model.pkl"
            scaler_file = f"{self.model_path}scaler.pkl"
            
            if os.path.exists(model_file) and os.path.exists(scaler_file):
                self.ml_model = joblib.load(model_file)
                self.scaler = joblib.load(scaler_file)
                self.is_trained = True
                print("✅ Pre-trained model loaded successfully!")
                return True
            else:
                print("⚠️ No pre-trained model found. Training new model...")
                return False
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def ml_based_recommendation(self, category_scores: Dict[str, float]) -> Dict[str, float]:
        """
        Machine learning based recommendation
        Returns probability scores for each stream
        """
        if not self.is_trained:
            if not self.load_model():
                self.train_ml_model()
        
        # Prepare input data
        features = [
            category_scores.get("logical_reasoning", 0),
            category_scores.get("creativity", 0),
            category_scores.get("social_skills", 0),
            category_scores.get("leadership", 0),
            category_scores.get("practical_abilities", 0)
        ]
        
        # Scale features
        features_scaled = self.scaler.transform([features])
        
        # Get probabilities
        probabilities = self.ml_model.predict_proba(features_scaled)[0]
        
        # Map to streams
        streams = ["Science", "Commerce", "Arts", "Vocational"]
        ml_scores = {streams[i]: prob * 100 for i, prob in enumerate(probabilities)}
        
        return ml_scores
    
    def hybrid_recommendation(self, category_scores: Dict[str, float], 
                           rule_weight: float = 0.6, ml_weight: float = 0.4) -> Dict[str, Any]:
        """
        Combine rule-based and ML recommendations for final prediction
        """
        # Get rule-based scores
        rule_scores = self.rule_based_recommendation(category_scores)
        
        # Get ML-based scores
        ml_scores = self.ml_based_recommendation(category_scores)
        
        # Combine scores
        combined_scores = {}
        for stream in rule_scores:
            combined_scores[stream] = (
                rule_weight * rule_scores[stream] + 
                ml_weight * ml_scores[stream]
            )
        
        # Get recommended stream
        recommended_stream = max(combined_scores, key=combined_scores.get)
        confidence_score = combined_scores[recommended_stream]
        
        # Normalize confidence score to 0-100
        max_possible = rule_weight * 100 + ml_weight * 100
        confidence_percentage = (confidence_score / max_possible) * 100
        
        return {
            "recommended_stream": recommended_stream,
            "confidence_score": round(confidence_percentage, 1),
            "stream_scores": {k: round(v, 1) for k, v in combined_scores.items()},
            "rule_based_scores": {k: round(v, 1) for k, v in rule_scores.items()},
            "ml_based_scores": {k: round(v, 1) for k, v in ml_scores.items()},
            "category_analysis": self.analyze_categories(category_scores)
        }
    
    def analyze_categories(self, category_scores: Dict[str, float]) -> Dict[str, str]:
        """Analyze category scores and provide insights"""
        analysis = {}
        
        for category, score in category_scores.items():
            category_name = category.replace("_", " ").title()
            
            if score >= 85:
                analysis[category] = f"Exceptional strength in {category_name} ({score:.1f}%)"
            elif score >= 70:
                analysis[category] = f"Strong aptitude in {category_name} ({score:.1f}%)"
            elif score >= 55:
                analysis[category] = f"Good potential in {category_name} ({score:.1f}%)"
            elif score >= 40:
                analysis[category] = f"Developing skills in {category_name} ({score:.1f}%)"
            else:
                analysis[category] = f"Area for improvement: {category_name} ({score:.1f}%)"
        
        return analysis
    
    def get_stream_specific_advice(self, recommended_stream: str, 
                                 category_scores: Dict[str, float]) -> List[str]:
        """Provide specific advice based on recommended stream and scores"""
        advice = []
        
        if recommended_stream == "Science":
            advice.append("🔬 Science stream is perfect for analytical minds who enjoy problem-solving.")
            
            if category_scores.get("logical_reasoning", 0) >= 80:
                advice.append("Your strong logical reasoning makes you ideal for fields like Engineering, Medicine, or Research.")
            
            if category_scores.get("practical_abilities", 0) >= 70:
                advice.append("Your practical skills would be valuable in Applied Sciences or Engineering.")
            
            advice.append("Consider subjects: Mathematics, Physics, Chemistry, Biology")
            advice.append("Career paths: Engineering, Medicine, Research, Technology, Data Science")
        
        elif recommended_stream == "Commerce":
            advice.append("💼 Commerce stream opens doors to business and financial careers.")
            
            if category_scores.get("leadership", 0) >= 75:
                advice.append("Your leadership skills are perfect for management and entrepreneurship.")
            
            if category_scores.get("social_skills", 0) >= 70:
                advice.append("Your social skills will help in sales, marketing, and client relations.")
            
            advice.append("Consider subjects: Accountancy, Business Studies, Economics, Mathematics")
            advice.append("Career paths: CA, Business, Finance, Marketing, Entrepreneurship")
        
        elif recommended_stream == "Arts":
            advice.append("🎨 Arts stream nurtures creativity and critical thinking.")
            
            if category_scores.get("creativity", 0) >= 80:
                advice.append("Your exceptional creativity opens up numerous artistic and design careers.")
            
            if category_scores.get("social_skills", 0) >= 65:
                advice.append("Your communication skills are valuable for media and humanities.")
            
            advice.append("Consider subjects: Literature, History, Psychology, Fine Arts, Political Science")
            advice.append("Career paths: Design, Media, Teaching, Psychology, Civil Services")
        
        elif recommended_stream == "Vocational":
            advice.append("🔧 Vocational training provides direct, practical career preparation.")
            
            if category_scores.get("practical_abilities", 0) >= 80:
                advice.append("Your excellent practical skills are perfect for hands-on careers.")
            
            advice.append("Consider areas: ITI courses, Polytechnic, Skill development programs")
            advice.append("Career paths: Technical trades, Hospitality, Automotive, Construction")
        
        return advice

# Global instance
recommendation_engine = CareerRecommendationEngine()
