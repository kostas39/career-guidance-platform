from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import httpx
from datetime import datetime
import sqlite3
import json
import os

from career_data import CAREER_DATA

@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Career Guidance API",
    description="AI-powered career recommendations for university students",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ML Service URL
ML_SERVICE_URL = os.getenv("ML_SERVICE_URL", "http://localhost:8001")

# Derive the SQLite file path from DATABASE_URL
# Formats: sqlite:///./careers.db  OR  sqlite:////app/data/careers.db
_raw_db_url = os.getenv("DATABASE_URL", "sqlite:///./careers.db")
DB_PATH = _raw_db_url.replace("sqlite:///", "", 1)   # strip the scheme prefix

# Pydantic models
class UserProfile(BaseModel):
    user_id: str
    name: str
    skills: List[str]
    interests: List[str]
    education_level: str
    preferred_industries: Optional[List[str]] = []

class UserProfileResponse(UserProfile):
    created_at: datetime
    updated_at: datetime

class RecommendationRequest(BaseModel):
    user_id: str
    skills: List[str]
    interests: List[str]
    top_n: int = Field(default=5, ge=1, le=20)

class CareerRecommendation(BaseModel):
    career_id: str
    title: str
    description: str
    required_skills: List[str]
    average_salary: Optional[str]
    growth_rate: Optional[str]
    match_score: float
    matching_skills: List[str]

class RoadmapPhase(BaseModel):
    phase: str
    title: str
    steps: List[str]

class Certification(BaseModel):
    name: str
    provider: str
    level: str
    free: bool

class Career(BaseModel):
    career_id: str
    title: str
    description: str
    required_skills: List[str]
    preferred_education: str
    average_salary: Optional[str]
    growth_rate: Optional[str]
    industry: str
    roadmap: List[RoadmapPhase] = []
    certifications: List[Certification] = []

# Database initialization
def init_db():
    os.makedirs(os.path.dirname(os.path.abspath(DB_PATH)), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            skills TEXT NOT NULL,
            interests TEXT NOT NULL,
            education_level TEXT NOT NULL,
            preferred_industries TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS careers (
            career_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            required_skills TEXT NOT NULL,
            preferred_education TEXT NOT NULL,
            average_salary TEXT,
            growth_rate TEXT,
            industry TEXT NOT NULL
        )
    """)

    # Insert sample careers - Expanded with diverse fields
    sample_careers = [
        # Technology Careers
        ("sw-eng-1", "Software Engineer", "Design, develop, and maintain software applications",
         '["Python", "JavaScript", "Problem Solving", "Algorithms"]', "Bachelor's", "£65,000", "22%", "Technology"),
        ("data-sci-1", "Data Scientist", "Analyze complex data to help companies make better decisions",
         '["Python", "Statistics", "Machine Learning", "SQL"]', "Master's", "£75,000", "35%", "Technology"),
        ("web-dev-1", "Web Developer", "Build and maintain websites and web applications",
         '["HTML", "CSS", "JavaScript", "React"]', "Bachelor's", "£45,000", "13%", "Technology"),
        ("ux-des-1", "UX Designer", "Design user-friendly interfaces and experiences",
         '["Design Thinking", "Wireframing", "User Research", "Figma"]', "Bachelor's", "£50,000", "13%", "Design"),
        ("dev-ops-1", "DevOps Engineer", "Manage CI/CD pipelines and infrastructure",
         '["Docker", "Kubernetes", "Linux", "Python", "CI/CD"]', "Bachelor's", "£70,000", "25%", "Technology"),
        ("cloud-eng-1", "Cloud Engineer", "Design and manage cloud infrastructure",
         '["AWS", "Azure", "GCP", "Terraform", "Networking"]', "Bachelor's", "£72,000", "28%", "Technology"),
        ("platform-eng-1", "Platform Engineer", "Build and maintain developer platforms and tools",
         '["Kubernetes", "Docker", "Linux", "Python", "CI/CD"]', "Bachelor's", "£75,000", "30%", "Technology"),
        ("sre-1", "Site Reliability Engineer", "Ensure system reliability and performance",
         '["Linux", "Python", "Kubernetes", "Monitoring", "Automation"]', "Bachelor's", "£80,000", "32%", "Technology"),
        ("cyber-sec-1", "Cybersecurity Analyst", "Protect systems and networks from security threats",
         '["Network Security", "Ethical Hacking", "Risk Analysis", "Python"]', "Bachelor's", "£60,000", "33%", "Technology"),
        ("ai-eng-1", "AI Engineer", "Develop artificial intelligence solutions",
         '["Python", "Deep Learning", "TensorFlow", "PyTorch", "NLP"]', "Master's", "£85,000", "38%", "Technology"),
        ("data-eng-1", "Data Engineer", "Build and maintain data pipelines and infrastructure",
         '["Python", "SQL", "Apache Spark", "ETL", "Cloud"]', "Bachelor's", "£68,000", "30%", "Technology"),
        ("game-dev-1", "Game Developer", "Create video games and interactive entertainment",
         '["Unity", "C#", "Game Design", "3D Graphics"]', "Bachelor's", "£45,000", "11%", "Technology"),
        ("mobile-dev-1", "Mobile Developer", "Develop mobile applications for iOS and Android",
         '["Swift", "Kotlin", "React Native", "Mobile UI"]', "Bachelor's", "£55,000", "19%", "Technology"),

        # Healthcare Careers
        ("nurse-1", "Registered Nurse", "Provide patient care and support in medical settings",
         '["Patient Care", "Medical Knowledge", "Communication", "Empathy"]', "Associate's", "£33,000", "9%", "Healthcare"),
        ("doctor-1", "Medical Doctor", "Diagnose and treat medical conditions",
         '["Medical Diagnosis", "Patient Care", "Clinical Skills", "Research"]', "Doctorate", "£82,000", "7%", "Healthcare"),
        ("pharmacist-1", "Pharmacist", "Dispense medications and provide pharmaceutical care",
         '["Pharmacy", "Drug Knowledge", "Patient Counseling", "Chemistry"]', "Doctorate", "£48,000", "6%", "Healthcare"),
        ("physical-therapist-1", "Physical Therapist", "Help patients recover mobility and manage pain",
         '["Rehabilitation", "Anatomy", "Patient Assessment", "Exercise Planning"]', "Doctorate", "£38,000", "18%", "Healthcare"),
        ("medical-researcher-1", "Medical Researcher", "Conduct research to advance medical knowledge",
         '["Research Methods", "Data Analysis", "Laboratory Skills", "Biology"]', "Doctorate", "£45,000", "10%", "Healthcare"),

        # Business & Finance Careers
        ("accountant-1", "Accountant", "Manage financial records and tax preparation",
         '["Accounting", "Financial Analysis", "Excel", "Tax Preparation"]', "Bachelor's", "£42,000", "7%", "Business"),
        ("financial-analyst-1", "Financial Analyst", "Analyze financial data and investment opportunities",
         '["Financial Modeling", "Data Analysis", "Excel", "Investment Analysis"]', "Bachelor's", "£50,000", "9%", "Business"),
        ("marketing-manager-1", "Marketing Manager", "Develop and execute marketing strategies",
         '["Marketing Strategy", "Communication", "Brand Management", "Analytics"]', "Bachelor's", "£55,000", "10%", "Business"),
        ("hr-manager-1", "Human Resources Manager", "Manage employee relations and recruitment",
         '["Recruitment", "Employee Relations", "Communication", "Leadership"]', "Bachelor's", "£52,000", "9%", "Business"),
        ("prod-mgr-1", "Product Manager", "Define product strategy and roadmap",
         '["Communication", "Strategy", "Analytics", "Leadership"]', "Bachelor's", "£65,000", "11%", "Business"),

        # Education Careers
        ("teacher-1", "Teacher", "Educate and inspire students in classroom settings",
         '["Teaching", "Communication", "Curriculum Development", "Patience"]', "Bachelor's", "£38,000", "8%", "Education"),
        ("professor-1", "University Professor", "Teach and conduct research at university level",
         '["Teaching", "Research", "Academic Writing", "Subject Expertise"]', "Doctorate", "£58,000", "12%", "Education"),
        ("school-counselor-1", "School Counselor", "Support student development and wellbeing",
         '["Counseling", "Communication", "Empathy", "Problem Solving"]', "Master's", "£35,000", "10%", "Education"),

        # Creative & Arts Careers
        ("graphic-designer-1", "Graphic Designer", "Create visual content and designs",
         '["Adobe Creative Suite", "Typography", "Visual Design", "Creativity"]', "Bachelor's", "£32,000", "3%", "Design"),
        ("writer-1", "Content Writer", "Create written content for various media",
         '["Writing", "Research", "SEO", "Creativity", "Communication"]', "Bachelor's", "£30,000", "9%", "Creative"),
        ("photographer-1", "Photographer", "Capture and edit professional photographs",
         '["Photography", "Photo Editing", "Creativity", "Composition"]', "Associate's", "£28,000", "9%", "Creative"),
        ("video-editor-1", "Video Editor", "Edit and produce video content",
         '["Video Editing", "Adobe Premiere", "Storytelling", "Creativity"]', "Bachelor's", "£35,000", "14%", "Creative"),
        ("musician-1", "Musician", "Perform and create music professionally",
         '["Music Theory", "Performance", "Composition", "Creativity"]', "Variable", "£25,000", "8%", "Creative"),

        # Engineering Careers
        ("mech-eng-1", "Mechanical Engineer", "Design and develop mechanical systems",
         '["CAD", "Thermodynamics", "Materials Science", "Problem Solving"]', "Bachelor's", "£45,000", "7%", "Engineering"),
        ("civil-eng-1", "Civil Engineer", "Design infrastructure and construction projects",
         '["Structural Design", "CAD", "Project Management", "Mathematics"]', "Bachelor's", "£42,000", "8%", "Engineering"),
        ("elec-eng-1", "Electrical Engineer", "Design electrical systems and components",
         '["Circuit Design", "Electronics", "Mathematics", "Problem Solving"]', "Bachelor's", "£48,000", "7%", "Engineering"),
        ("chem-eng-1", "Chemical Engineer", "Design chemical manufacturing processes",
         '["Chemistry", "Process Design", "Mathematics", "Safety"]', "Bachelor's", "£50,000", "9%", "Engineering"),

        # Science Careers
        ("biologist-1", "Biologist", "Study living organisms and ecosystems",
         '["Biology", "Research", "Laboratory Skills", "Data Analysis"]', "Bachelor's", "£32,000", "5%", "Science"),
        ("chemist-1", "Chemist", "Conduct chemical research and analysis",
         '["Chemistry", "Laboratory Skills", "Analysis", "Research"]', "Bachelor's", "£35,000", "6%", "Science"),
        ("environmental-scientist-1", "Environmental Scientist", "Study and protect the environment",
         '["Environmental Science", "Data Analysis", "Field Research", "Sustainability"]', "Bachelor's", "£30,000", "8%", "Science"),

        # Legal Careers
        ("lawyer-1", "Lawyer", "Provide legal counsel and representation",
         '["Legal Research", "Writing", "Critical Thinking", "Communication"]', "Doctorate", "£75,000", "10%", "Legal"),
        ("paralegal-1", "Paralegal", "Assist lawyers with legal work",
         '["Legal Research", "Documentation", "Organization", "Communication"]', "Associate's", "£28,000", "12%", "Legal"),

        # Social Services & Psychology
        ("social-worker-1", "Social Worker", "Help individuals and communities overcome challenges",
         '["Counseling", "Empathy", "Communication", "Crisis Intervention"]', "Master's", "£35,000", "12%", "Social Services"),
        ("psychologist-1", "Psychologist", "Study behavior and provide mental health treatment",
         '["Psychology", "Counseling", "Research", "Empathy"]', "Doctorate", "£48,000", "8%", "Healthcare"),

        # Trades & Skilled Labor
        ("electrician-1", "Electrician", "Install and maintain electrical systems",
         '["Electrical Systems", "Problem Solving", "Safety", "Technical Skills"]', "Apprenticeship", "£35,000", "8%", "Trades"),
        ("plumber-1", "Plumber", "Install and repair plumbing systems",
         '["Plumbing", "Problem Solving", "Manual Skills", "Customer Service"]', "Apprenticeship", "£32,000", "5%", "Trades"),
        ("carpenter-1", "Carpenter", "Construct and repair building structures",
         '["Woodworking", "Construction", "Measurement", "Problem Solving"]', "Apprenticeship", "£30,000", "8%", "Trades"),

        # Hospitality & Service
        ("chef-1", "Chef", "Prepare and create culinary dishes",
         '["Cooking", "Creativity", "Kitchen Management", "Food Safety"]', "Certificate", "£28,000", "15%", "Hospitality"),
        ("hotel-manager-1", "Hotel Manager", "Oversee hotel operations and guest services",
         '["Management", "Customer Service", "Leadership", "Organization"]', "Bachelor's", "£42,000", "11%", "Hospitality"),

        # Administration & Operations
        ("exec-assistant-1", "Executive Assistant", "Support senior executives with strategic coordination and administration",
         '["Calendar Management", "Communication", "Microsoft Office", "Project Coordination", "Stakeholder Management"]', "Bachelor's", "£38,000", "8%", "Business"),
        ("proj-mgr-1", "Project Manager", "Plan, execute, and close projects on time and within budget",
         '["Project Planning", "Risk Management", "Stakeholder Communication", "Agile", "Budgeting"]', "Bachelor's", "£55,000", "11%", "Business"),
        ("business-analyst-1", "Business Analyst", "Bridge business needs and technology solutions through analysis",
         '["Requirements Gathering", "Process Mapping", "SQL", "Data Analysis", "Communication"]', "Bachelor's", "£50,000", "14%", "Business"),
        ("operations-mgr-1", "Operations Manager", "Oversee day-to-day operations to improve efficiency and performance",
         '["Operations Management", "Process Improvement", "Leadership", "Data Analysis", "Budget Management"]', "Bachelor's", "£48,000", "9%", "Business"),
        ("supply-chain-1", "Supply Chain Manager", "Manage procurement, logistics, and supplier relationships",
         '["Logistics", "Procurement", "Data Analysis", "Supplier Management", "SAP"]', "Bachelor's", "£52,000", "7%", "Business"),

        # Finance (additional)
        ("actuary-1", "Actuary", "Analyse financial risk using mathematics and statistics",
         '["Statistics", "Mathematics", "Risk Analysis", "Excel", "Financial Modelling"]', "Bachelor's", "£70,000", "10%", "Finance"),

        # Healthcare (additional)
        ("dentist-1", "Dentist", "Diagnose and treat conditions affecting teeth, gums, and oral health",
         '["Dental Procedures", "Patient Care", "Clinical Skills", "Anatomy", "Attention to Detail"]', "Doctorate", "£68,000", "7%", "Healthcare"),
        ("occupational-therapist-1", "Occupational Therapist", "Help people participate in meaningful activities despite illness or disability",
         '["Patient Assessment", "Rehabilitation", "Communication", "Empathy", "Problem Solving"]', "Bachelor's", "£36,000", "12%", "Healthcare"),
        ("personal-trainer-1", "Personal Trainer", "Design and deliver fitness programmes for individual clients",
         '["Exercise Programming", "Nutrition", "Motivation", "Client Assessment", "Anatomy"]', "Certificate", "£28,000", "10%", "Fitness"),

        # Design & Architecture
        ("architect-1", "Architect", "Design and oversee the construction of buildings and structures",
         '["Architectural Design", "AutoCAD", "Revit", "Planning Law", "Project Management"]', "Master's", "£46,000", "7%", "Architecture"),
        ("interior-designer-1", "Interior Designer", "Create functional and aesthetically pleasing interior spaces",
         '["Space Planning", "AutoCAD", "3D Rendering", "Colour Theory", "Client Management"]', "Bachelor's", "£32,000", "5%", "Design"),

        # Media & Communications
        ("journalist-1", "Journalist", "Research, write, and report news and stories across print, broadcast, and digital media",
         '["Writing", "Research", "Interviewing", "Social Media", "News Judgment"]', "Bachelor's", "£30,000", "3%", "Media"),
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO careers VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        sample_careers
    )

    conn.commit()
    conn.close()

# Helper functions
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Routes
@app.get("/")
async def root():
    return {
        "message": "Career Guidance API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/users/profile", response_model=UserProfileResponse)
async def create_or_update_profile(profile: UserProfile):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT OR REPLACE INTO users
           (user_id, name, skills, interests, education_level, preferred_industries, updated_at)
           VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)""",
        (
            profile.user_id,
            profile.name,
            json.dumps(profile.skills),
            json.dumps(profile.interests),
            profile.education_level,
            json.dumps(profile.preferred_industries)
        )
    )
    conn.commit()

    cursor.execute("SELECT * FROM users WHERE user_id = ?", (profile.user_id,))
    row = cursor.fetchone()
    conn.close()

    return {
        "user_id": row["user_id"],
        "name": row["name"],
        "skills": json.loads(row["skills"]),
        "interests": json.loads(row["interests"]),
        "education_level": row["education_level"],
        "preferred_industries": json.loads(row["preferred_industries"]),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"]
    }

@app.get("/api/users/{user_id}", response_model=UserProfileResponse)
async def get_user_profile(user_id: str):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "user_id": row["user_id"],
        "name": row["name"],
        "skills": json.loads(row["skills"]),
        "interests": json.loads(row["interests"]),
        "education_level": row["education_level"],
        "preferred_industries": json.loads(row["preferred_industries"]),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"]
    }

@app.post("/api/recommendations", response_model=List[CareerRecommendation])
async def get_recommendations(request: RecommendationRequest):
    # Get all careers from database
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM careers")
    careers = cursor.fetchall()
    conn.close()

    # Call ML service for recommendations
    try:
        async with httpx.AsyncClient() as client:
            ml_response = await client.post(
                f"{ML_SERVICE_URL}/predict",
                json={
                    "skills": request.skills,
                    "interests": request.interests,
                    "top_n": request.top_n
                },
                timeout=30.0
            )
            ml_response.raise_for_status()
            ml_recommendations = ml_response.json()
    except Exception as e:
        # Fallback to simple matching if ML service is unavailable
        ml_recommendations = {"recommendations": [
            {"career_id": career["career_id"], "score": 0.5}
            for career in careers[:request.top_n]
        ]}

    # Combine ML results with career details
    recommendations = []
    career_dict = {career["career_id"]: career for career in careers}

    for rec in ml_recommendations.get("recommendations", [])[:request.top_n]:
        career_id = rec["career_id"]
        if career_id in career_dict:
            career = career_dict[career_id]
            required_skills = json.loads(career["required_skills"])
            user_skills_lower = {s.lower() for s in request.skills}
            matching_skills = [s for s in required_skills if s.lower() in user_skills_lower]

            recommendations.append({
                "career_id": career_id,
                "title": career["title"],
                "description": career["description"],
                "required_skills": required_skills,
                "average_salary": career["average_salary"],
                "growth_rate": career["growth_rate"],
                "match_score": rec["score"],
                "matching_skills": matching_skills
            })

    return recommendations

@app.get("/api/careers", response_model=List[Career])
async def list_careers(industry: Optional[str] = None):
    conn = get_db()
    cursor = conn.cursor()

    if industry:
        cursor.execute("SELECT * FROM careers WHERE industry = ?", (industry,))
    else:
        cursor.execute("SELECT * FROM careers")

    rows = cursor.fetchall()
    conn.close()

    return [_enrich_career(row) for row in rows]

@app.get("/api/careers/{career_id}", response_model=Career)
async def get_career_details(career_id: str):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM careers WHERE career_id = ?", (career_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Career not found")

    return _enrich_career(row)


def _enrich_career(row: sqlite3.Row) -> dict:
    """Build a Career dict from a DB row, injecting roadmap + certifications."""
    cid = row["career_id"]
    enrichment = CAREER_DATA.get(cid, {})
    return {
        "career_id": cid,
        "title": row["title"],
        "description": row["description"],
        "required_skills": json.loads(row["required_skills"]),
        "preferred_education": row["preferred_education"],
        "average_salary": row["average_salary"],
        "growth_rate": row["growth_rate"],
        "industry": row["industry"],
        "roadmap": enrichment.get("roadmap", []),
        "certifications": enrichment.get("certifications", []),
    }

@app.get("/api/skills")
async def get_all_skills():
    """Get list of all available skills from careers"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT required_skills FROM careers")
    rows = cursor.fetchall()
    conn.close()

    all_skills = set()
    for row in rows:
        skills = json.loads(row["required_skills"])
        all_skills.update(skills)

    return {"skills": sorted(list(all_skills))}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
