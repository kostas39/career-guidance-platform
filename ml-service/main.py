from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import os
from datetime import datetime

@asynccontextmanager
async def lifespan(_: FastAPI):
    load_model()
    yield

app = FastAPI(
    title="Career Recommendation ML Service",
    description="Machine learning service for career recommendations",
    version="1.0.0",
    lifespan=lifespan,
)

# Pydantic models
class PredictionRequest(BaseModel):
    skills: List[str]
    interests: List[str]
    top_n: int = Field(default=5, ge=1, le=20)

class CareerScore(BaseModel):
    career_id: str
    score: float

class PredictionResponse(BaseModel):
    recommendations: List[CareerScore]
    model_version: str
    timestamp: str

# Global model storage
MODEL_PATH = os.getenv("MODEL_PATH", "/app/models/career_model.pkl")
model_data = None

# Career database (in production, this would come from a database)
CAREERS_DATA = [
    # Technology Careers
    {
        "career_id": "sw-eng-1",
        "title": "Software Engineer",
        "skills": ["Python", "JavaScript", "Problem Solving", "Algorithms", "Data Structures"],
        "interests": ["Technology", "Programming", "Problem Solving", "Innovation"]
    },
    {
        "career_id": "data-sci-1",
        "title": "Data Scientist",
        "skills": ["Python", "Statistics", "Machine Learning", "SQL", "Data Analysis"],
        "interests": ["Data", "Analytics", "Mathematics", "Research", "Technology"]
    },
    {
        "career_id": "web-dev-1",
        "title": "Web Developer",
        "skills": ["HTML", "CSS", "JavaScript", "React", "Web Design"],
        "interests": ["Web Development", "Design", "Technology", "User Experience"]
    },
    {
        "career_id": "ux-des-1",
        "title": "UX Designer",
        "skills": ["Design Thinking", "Wireframing", "User Research", "Figma", "Prototyping"],
        "interests": ["Design", "User Experience", "Creativity", "Psychology"]
    },
    {
        "career_id": "dev-ops-1",
        "title": "DevOps Engineer",
        "skills": ["Docker", "Kubernetes", "Linux", "Python", "CI/CD", "Cloud Computing"],
        "interests": ["Technology", "Automation", "Infrastructure", "Cloud"]
    },
    {
        "career_id": "cloud-eng-1",
        "title": "Cloud Engineer",
        "skills": ["AWS", "Azure", "GCP", "Terraform", "Cloud Architecture", "Networking", "Linux"],
        "interests": ["Cloud", "Infrastructure", "Scalability", "Technology", "Automation"]
    },
    {
        "career_id": "platform-eng-1",
        "title": "Platform Engineer",
        "skills": ["Kubernetes", "Docker", "Linux", "Python", "Infrastructure as Code", "CI/CD", "Monitoring"],
        "interests": ["Platform", "Infrastructure", "Developer Experience", "Automation", "Technology"]
    },
    {
        "career_id": "sre-1",
        "title": "Site Reliability Engineer",
        "skills": ["Linux", "Python", "Kubernetes", "Monitoring", "Incident Response", "Automation", "Cloud"],
        "interests": ["Reliability", "Automation", "Infrastructure", "Problem Solving", "Technology"]
    },
    {
        "career_id": "cyber-sec-1",
        "title": "Cybersecurity Analyst",
        "skills": ["Network Security", "Ethical Hacking", "Risk Analysis", "Python", "Security Protocols"],
        "interests": ["Security", "Technology", "Problem Solving", "Protection"]
    },
    {
        "career_id": "ai-eng-1",
        "title": "AI Engineer",
        "skills": ["Python", "Deep Learning", "TensorFlow", "PyTorch", "NLP", "Computer Vision", "ML"],
        "interests": ["AI", "Machine Learning", "Research", "Innovation", "Technology"]
    },

    # Healthcare Careers
    {
        "career_id": "nurse-1",
        "title": "Registered Nurse",
        "skills": ["Patient Care", "Medical Knowledge", "Communication", "Empathy", "Critical Thinking"],
        "interests": ["Healthcare", "Helping Others", "Medicine", "Patient Care", "Science"]
    },
    {
        "career_id": "doctor-1",
        "title": "Medical Doctor",
        "skills": ["Medical Diagnosis", "Patient Care", "Surgery", "Clinical Skills", "Research"],
        "interests": ["Healthcare", "Medicine", "Science", "Helping Others", "Problem Solving"]
    },
    {
        "career_id": "pharmacist-1",
        "title": "Pharmacist",
        "skills": ["Pharmacy", "Drug Knowledge", "Patient Counseling", "Chemistry", "Attention to Detail"],
        "interests": ["Healthcare", "Medicine", "Chemistry", "Helping Others", "Science"]
    },
    {
        "career_id": "physical-therapist-1",
        "title": "Physical Therapist",
        "skills": ["Rehabilitation", "Anatomy", "Patient Assessment", "Exercise Planning", "Communication"],
        "interests": ["Healthcare", "Helping Others", "Physical Fitness", "Patient Recovery", "Science"]
    },
    {
        "career_id": "medical-researcher-1",
        "title": "Medical Researcher",
        "skills": ["Research Methods", "Data Analysis", "Laboratory Skills", "Scientific Writing", "Biology"],
        "interests": ["Research", "Science", "Healthcare", "Innovation", "Discovery"]
    },

    # Business & Finance Careers
    {
        "career_id": "accountant-1",
        "title": "Accountant",
        "skills": ["Accounting", "Financial Analysis", "Excel", "Tax Preparation", "Attention to Detail"],
        "interests": ["Finance", "Numbers", "Business", "Problem Solving", "Organization"]
    },
    {
        "career_id": "financial-analyst-1",
        "title": "Financial Analyst",
        "skills": ["Financial Modeling", "Data Analysis", "Excel", "Investment Analysis", "Economics"],
        "interests": ["Finance", "Business", "Markets", "Analytics", "Strategy"]
    },
    {
        "career_id": "marketing-manager-1",
        "title": "Marketing Manager",
        "skills": ["Marketing Strategy", "Communication", "Brand Management", "Analytics", "Creativity"],
        "interests": ["Marketing", "Business", "Creativity", "Strategy", "Communication"]
    },
    {
        "career_id": "hr-manager-1",
        "title": "Human Resources Manager",
        "skills": ["Recruitment", "Employee Relations", "Communication", "Leadership", "Conflict Resolution"],
        "interests": ["People", "Business", "Communication", "Leadership", "Organization"]
    },
    {
        "career_id": "prod-mgr-1",
        "title": "Product Manager",
        "skills": ["Communication", "Strategy", "Analytics", "Leadership", "Project Management"],
        "interests": ["Business", "Strategy", "Innovation", "Leadership", "Technology"]
    },

    # Education Careers
    {
        "career_id": "teacher-1",
        "title": "Teacher",
        "skills": ["Teaching", "Communication", "Curriculum Development", "Patience", "Classroom Management"],
        "interests": ["Education", "Helping Others", "Communication", "Learning", "Children"]
    },
    {
        "career_id": "professor-1",
        "title": "University Professor",
        "skills": ["Teaching", "Research", "Academic Writing", "Subject Expertise", "Mentoring"],
        "interests": ["Education", "Research", "Academia", "Knowledge", "Teaching"]
    },
    {
        "career_id": "school-counselor-1",
        "title": "School Counselor",
        "skills": ["Counseling", "Communication", "Empathy", "Problem Solving", "Psychology"],
        "interests": ["Education", "Helping Others", "Psychology", "Youth Development", "Communication"]
    },

    # Creative & Arts Careers
    {
        "career_id": "graphic-designer-1",
        "title": "Graphic Designer",
        "skills": ["Adobe Creative Suite", "Typography", "Visual Design", "Creativity", "Branding"],
        "interests": ["Design", "Creativity", "Art", "Visual Communication", "Aesthetics"]
    },
    {
        "career_id": "writer-1",
        "title": "Content Writer",
        "skills": ["Writing", "Research", "SEO", "Creativity", "Communication"],
        "interests": ["Writing", "Creativity", "Communication", "Storytelling", "Research"]
    },
    {
        "career_id": "photographer-1",
        "title": "Photographer",
        "skills": ["Photography", "Photo Editing", "Creativity", "Composition", "Lighting"],
        "interests": ["Art", "Creativity", "Visual Arts", "Aesthetics", "Storytelling"]
    },
    {
        "career_id": "video-editor-1",
        "title": "Video Editor",
        "skills": ["Video Editing", "Adobe Premiere", "Storytelling", "Creativity", "Attention to Detail"],
        "interests": ["Video", "Creativity", "Storytelling", "Media", "Art"]
    },
    {
        "career_id": "musician-1",
        "title": "Musician",
        "skills": ["Music Theory", "Performance", "Composition", "Creativity", "Instrument Mastery"],
        "interests": ["Music", "Art", "Creativity", "Performance", "Expression"]
    },

    # Engineering Careers
    {
        "career_id": "mech-eng-1",
        "title": "Mechanical Engineer",
        "skills": ["CAD", "Thermodynamics", "Materials Science", "Problem Solving", "Physics"],
        "interests": ["Engineering", "Design", "Problem Solving", "Innovation", "Manufacturing"]
    },
    {
        "career_id": "civil-eng-1",
        "title": "Civil Engineer",
        "skills": ["Structural Design", "CAD", "Project Management", "Mathematics", "Construction"],
        "interests": ["Engineering", "Infrastructure", "Construction", "Problem Solving", "Design"]
    },
    {
        "career_id": "elec-eng-1",
        "title": "Electrical Engineer",
        "skills": ["Circuit Design", "Electronics", "Mathematics", "Problem Solving", "Automation"],
        "interests": ["Engineering", "Technology", "Electronics", "Innovation", "Problem Solving"]
    },
    {
        "career_id": "chem-eng-1",
        "title": "Chemical Engineer",
        "skills": ["Chemistry", "Process Design", "Mathematics", "Safety", "Problem Solving"],
        "interests": ["Engineering", "Chemistry", "Manufacturing", "Problem Solving", "Science"]
    },

    # Science Careers
    {
        "career_id": "biologist-1",
        "title": "Biologist",
        "skills": ["Biology", "Research", "Laboratory Skills", "Data Analysis", "Scientific Writing"],
        "interests": ["Science", "Nature", "Research", "Biology", "Discovery"]
    },
    {
        "career_id": "chemist-1",
        "title": "Chemist",
        "skills": ["Chemistry", "Laboratory Skills", "Analysis", "Research", "Problem Solving"],
        "interests": ["Science", "Chemistry", "Research", "Experimentation", "Discovery"]
    },
    {
        "career_id": "environmental-scientist-1",
        "title": "Environmental Scientist",
        "skills": ["Environmental Science", "Data Analysis", "Field Research", "Sustainability", "GIS"],
        "interests": ["Environment", "Science", "Sustainability", "Nature", "Conservation"]
    },

    # Legal Careers
    {
        "career_id": "lawyer-1",
        "title": "Lawyer",
        "skills": ["Legal Research", "Writing", "Critical Thinking", "Communication", "Advocacy"],
        "interests": ["Law", "Justice", "Communication", "Problem Solving", "Advocacy"]
    },
    {
        "career_id": "paralegal-1",
        "title": "Paralegal",
        "skills": ["Legal Research", "Documentation", "Organization", "Communication", "Attention to Detail"],
        "interests": ["Law", "Research", "Organization", "Justice", "Helping Others"]
    },

    # Social Services & Psychology
    {
        "career_id": "social-worker-1",
        "title": "Social Worker",
        "skills": ["Counseling", "Empathy", "Communication", "Crisis Intervention", "Case Management"],
        "interests": ["Helping Others", "Social Justice", "Community", "Psychology", "Advocacy"]
    },
    {
        "career_id": "psychologist-1",
        "title": "Psychologist",
        "skills": ["Psychology", "Counseling", "Research", "Empathy", "Communication"],
        "interests": ["Psychology", "Helping Others", "Mental Health", "Research", "Human Behavior"]
    },

    # Trades & Skilled Labor
    {
        "career_id": "electrician-1",
        "title": "Electrician",
        "skills": ["Electrical Systems", "Problem Solving", "Safety", "Manual Dexterity", "Technical Skills"],
        "interests": ["Construction", "Problem Solving", "Hands-on Work", "Technology", "Building"]
    },
    {
        "career_id": "plumber-1",
        "title": "Plumber",
        "skills": ["Plumbing", "Problem Solving", "Manual Skills", "Customer Service", "Safety"],
        "interests": ["Construction", "Hands-on Work", "Problem Solving", "Building", "Helping Others"]
    },
    {
        "career_id": "carpenter-1",
        "title": "Carpenter",
        "skills": ["Woodworking", "Construction", "Measurement", "Problem Solving", "Craftsmanship"],
        "interests": ["Construction", "Hands-on Work", "Building", "Craftsmanship", "Design"]
    },

    # Hospitality & Service
    {
        "career_id": "chef-1",
        "title": "Chef",
        "skills": ["Cooking", "Creativity", "Kitchen Management", "Food Safety", "Recipe Development"],
        "interests": ["Cooking", "Creativity", "Food", "Hospitality", "Art"]
    },
    {
        "career_id": "hotel-manager-1",
        "title": "Hotel Manager",
        "skills": ["Management", "Customer Service", "Leadership", "Organization", "Communication"],
        "interests": ["Hospitality", "Leadership", "Customer Service", "Business", "People"]
    },

    # Additional Tech Careers
    {
        "career_id": "data-eng-1",
        "title": "Data Engineer",
        "skills": ["Python", "SQL", "Apache Spark", "ETL", "Data Pipelines", "Cloud", "Big Data"],
        "interests": ["Data", "Engineering", "Technology", "Infrastructure", "Analytics"]
    },
    {
        "career_id": "game-dev-1",
        "title": "Game Developer",
        "skills": ["Unity", "C#", "Game Design", "3D Graphics", "Programming", "Problem Solving"],
        "interests": ["Gaming", "Technology", "Creativity", "Entertainment", "Innovation"]
    },
    {
        "career_id": "mobile-dev-1",
        "title": "Mobile Developer",
        "skills": ["Swift", "Kotlin", "React Native", "Mobile UI", "API Integration"],
        "interests": ["Mobile Technology", "App Development", "User Experience", "Technology"]
    },

    # Administration & Operations
    {
        "career_id": "exec-assistant-1",
        "title": "Executive Assistant",
        "skills": ["Calendar Management", "Communication", "Microsoft Office", "Project Coordination", "Stakeholder Management", "Discretion", "Organisation"],
        "interests": ["Organisation", "Business", "Communication", "Leadership", "People", "Administration"]
    },
    {
        "career_id": "proj-mgr-1",
        "title": "Project Manager",
        "skills": ["Project Planning", "Risk Management", "Stakeholder Communication", "Agile", "Budgeting", "PRINCE2", "Jira"],
        "interests": ["Leadership", "Business", "Strategy", "Organisation", "Problem Solving", "Delivery"]
    },
    {
        "career_id": "business-analyst-1",
        "title": "Business Analyst",
        "skills": ["Requirements Gathering", "Process Mapping", "SQL", "Data Analysis", "Communication", "BPMN", "User Stories"],
        "interests": ["Business", "Data", "Problem Solving", "Analytics", "Strategy", "Technology"]
    },
    {
        "career_id": "operations-mgr-1",
        "title": "Operations Manager",
        "skills": ["Operations Management", "Process Improvement", "Leadership", "Data Analysis", "Budget Management", "Lean", "Six Sigma"],
        "interests": ["Business", "Leadership", "Problem Solving", "Strategy", "Organisation", "Efficiency"]
    },
    {
        "career_id": "supply-chain-1",
        "title": "Supply Chain Manager",
        "skills": ["Logistics", "Procurement", "Data Analysis", "Supplier Management", "SAP", "Inventory Management", "Forecasting"],
        "interests": ["Business", "Operations", "Analytics", "Strategy", "Organisation", "Global Trade"]
    },

    # Finance (additional)
    {
        "career_id": "actuary-1",
        "title": "Actuary",
        "skills": ["Statistics", "Mathematics", "Risk Analysis", "Excel", "Financial Modelling", "R", "Python"],
        "interests": ["Mathematics", "Finance", "Data", "Problem Solving", "Research", "Risk"]
    },

    # Healthcare (additional)
    {
        "career_id": "dentist-1",
        "title": "Dentist",
        "skills": ["Dental Procedures", "Patient Care", "Clinical Skills", "Anatomy", "Attention to Detail", "Dexterity"],
        "interests": ["Healthcare", "Science", "Helping Others", "Medicine", "Patient Care", "Biology"]
    },
    {
        "career_id": "occupational-therapist-1",
        "title": "Occupational Therapist",
        "skills": ["Patient Assessment", "Rehabilitation", "Communication", "Empathy", "Problem Solving", "Therapeutic Exercise"],
        "interests": ["Healthcare", "Helping Others", "Psychology", "Physical Fitness", "Science", "Wellbeing"]
    },
    {
        "career_id": "personal-trainer-1",
        "title": "Personal Trainer",
        "skills": ["Exercise Programming", "Nutrition", "Motivation", "Client Assessment", "Anatomy", "Coaching"],
        "interests": ["Physical Fitness", "Helping Others", "Health", "Sport", "Science", "Wellbeing"]
    },

    # Design & Architecture
    {
        "career_id": "architect-1",
        "title": "Architect",
        "skills": ["Architectural Design", "AutoCAD", "Revit", "Planning Law", "Project Management", "3D Modelling"],
        "interests": ["Design", "Architecture", "Engineering", "Creativity", "Environment", "Building"]
    },
    {
        "career_id": "interior-designer-1",
        "title": "Interior Designer",
        "skills": ["Space Planning", "AutoCAD", "3D Rendering", "Colour Theory", "Client Management", "Material Specification"],
        "interests": ["Design", "Creativity", "Architecture", "Art", "Aesthetics", "Interiors"]
    },

    # Media & Communications
    {
        "career_id": "journalist-1",
        "title": "Journalist",
        "skills": ["Writing", "Research", "Interviewing", "Social Media", "News Judgment", "Shorthand", "Fact-Checking"],
        "interests": ["Writing", "Communication", "Current Affairs", "Research", "Storytelling", "Media"]
    },
]

def train_content_based_model():
    """Train a content-based recommendation model using TF-IDF"""
    # Create feature text for each career
    career_features = []
    for career in CAREERS_DATA:
        # Combine skills and interests into a single feature string
        feature_text = " ".join(career["skills"] + career["interests"])
        career_features.append(feature_text)

    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        lowercase=True,
        max_features=100,
        ngram_range=(1, 2)
    )

    # Fit and transform the career features
    career_vectors = vectorizer.fit_transform(career_features)

    # Save model data
    model = {
        "vectorizer": vectorizer,
        "career_vectors": career_vectors,
        "career_ids": [c["career_id"] for c in CAREERS_DATA],
        "version": "1.0.0",
        "trained_at": datetime.now().isoformat()
    }

    # Save to disk
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model

def load_model():
    """Load the trained model"""
    global model_data

    if os.path.exists(MODEL_PATH):
        model_data = joblib.load(MODEL_PATH)
        print(f"Model loaded from {MODEL_PATH}")
    else:
        print("No model found, training new model...")
        model_data = train_content_based_model()
        print(f"Model trained and saved to {MODEL_PATH}")

    return model_data

def normalize_skill(skill: str) -> str:
    """Normalize skill names to handle common variations and synonyms"""
    skill_lower = skill.lower().strip()

    # Common skill synonyms and abbreviations
    skill_mapping = {
        'k8s': 'kubernetes',
        'js': 'javascript',
        'ts': 'typescript',
        'py': 'python',
        'ml': 'machine learning',
        'ai': 'artificial intelligence',
        'dl': 'deep learning',
        'ci/cd': 'cicd',
        'ui/ux': 'ui ux design',
        'api': 'api',
        'sql': 'sql',
        'nosql': 'nosql',
        'aws': 'aws cloud',
        'azure': 'azure cloud',
        'gcp': 'google cloud',
        'react.js': 'react',
        'node.js': 'nodejs node',
        'vue.js': 'vue',
        'c++': 'cpp',
        'c#': 'csharp',
    }

    # Check if skill has a mapping
    if skill_lower in skill_mapping:
        return skill_mapping[skill_lower]

    # Return original skill in lowercase
    return skill_lower

def get_recommendations(skills: List[str], interests: List[str], top_n: int = 5):
    """Get career recommendations based on user skills and interests"""
    if model_data is None:
        raise Exception("Model not loaded")

    # Normalize and expand skills
    normalized_skills = []
    for skill in skills:
        normalized = normalize_skill(skill)
        normalized_skills.append(normalized)
        # Also add original for better matching
        normalized_skills.append(skill.lower())

    # Normalize interests
    normalized_interests = [interest.lower() for interest in interests]

    # Combine user skills and interests (with normalization)
    user_features = " ".join(normalized_skills + normalized_interests)

    # Transform user features using the trained vectorizer
    user_vector = model_data["vectorizer"].transform([user_features])

    # Calculate cosine similarity between user and all careers
    similarities = cosine_similarity(user_vector, model_data["career_vectors"])[0]

    # Get top N recommendations
    top_indices = np.argsort(similarities)[::-1][:top_n]

    recommendations = []
    for idx in top_indices:
        recommendations.append({
            "career_id": model_data["career_ids"][idx],
            "score": float(similarities[idx])
        })

    return recommendations

@app.get("/")
async def root():
    return {
        "message": "Career Recommendation ML Service",
        "version": "1.0.0",
        "model_version": model_data["version"] if model_data else "not loaded"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": model_data is not None,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """Get career recommendations"""
    try:
        recommendations = get_recommendations(
            skills=request.skills,
            interests=request.interests,
            top_n=request.top_n
        )

        return {
            "recommendations": recommendations,
            "model_version": model_data["version"],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/retrain")
async def retrain_model():
    """Retrain the recommendation model"""
    try:
        global model_data
        model_data = train_content_based_model()
        return {
            "status": "success",
            "message": "Model retrained successfully",
            "model_version": model_data["version"],
            "trained_at": model_data["trained_at"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Training error: {str(e)}")

@app.get("/model/info")
async def model_info():
    """Get information about the current model"""
    if model_data is None:
        raise HTTPException(status_code=404, detail="Model not loaded")

    return {
        "version": model_data["version"],
        "trained_at": model_data["trained_at"],
        "num_careers": len(model_data["career_ids"]),
        "career_ids": model_data["career_ids"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
