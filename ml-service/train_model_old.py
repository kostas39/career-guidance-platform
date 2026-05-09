"""
Script to train the career recommendation model
Run this before starting the ML service for the first time
"""
import os
import sys
import joblib
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer

# Career database
CAREERS_DATA = [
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
        "career_id": "prod-mgr-1",
        "title": "Product Manager",
        "skills": ["Communication", "Strategy", "Analytics", "Leadership", "Project Management"],
        "interests": ["Business", "Strategy", "Innovation", "Leadership", "Technology"]
    },
    {
        "career_id": "ml-eng-1",
        "title": "Machine Learning Engineer",
        "skills": ["Python", "TensorFlow", "Machine Learning", "Deep Learning", "Data Engineering"],
        "interests": ["AI", "Machine Learning", "Technology", "Research", "Innovation"]
    },
    {
        "career_id": "cyber-sec-1",
        "title": "Cybersecurity Analyst",
        "skills": ["Network Security", "Ethical Hacking", "Risk Analysis", "Python", "Security Protocols"],
        "interests": ["Security", "Technology", "Problem Solving", "Protection"]
    },
    {
        "career_id": "bus-analyst-1",
        "title": "Business Analyst",
        "skills": ["SQL", "Communication", "Requirements Analysis", "Excel", "Data Visualization"],
        "interests": ["Business", "Analytics", "Problem Solving", "Communication"]
    },
    {
        "career_id": "dev-ops-1",
        "title": "DevOps Engineer",
        "skills": ["Docker", "Kubernetes", "Linux", "Python", "CI/CD", "Cloud Computing"],
        "interests": ["Technology", "Automation", "Infrastructure", "Cloud"]
    },
    {
        "career_id": "mobile-dev-1",
        "title": "Mobile Developer",
        "skills": ["Swift", "Kotlin", "React Native", "Mobile UI", "API Integration"],
        "interests": ["Mobile Technology", "App Development", "User Experience", "Technology"]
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
        "title": "Site Reliability Engineer (SRE)",
        "skills": ["Linux", "Python", "Kubernetes", "Monitoring", "Incident Response", "Automation", "Cloud"],
        "interests": ["Reliability", "Automation", "Infrastructure", "Problem Solving", "Technology"]
    },
    {
        "career_id": "data-eng-1",
        "title": "Data Engineer",
        "skills": ["Python", "SQL", "Apache Spark", "ETL", "Data Pipelines", "Cloud", "Big Data"],
        "interests": ["Data", "Engineering", "Technology", "Infrastructure", "Analytics"]
    },
    {
        "career_id": "cloud-arch-1",
        "title": "Cloud Architect",
        "skills": ["AWS", "Azure", "Cloud Design", "System Architecture", "Security", "Networking", "Terraform"],
        "interests": ["Cloud", "Architecture", "Design", "Scalability", "Technology"]
    },
    {
        "career_id": "security-eng-1",
        "title": "Security Engineer",
        "skills": ["Security", "Penetration Testing", "Linux", "Python", "Cloud Security", "Compliance"],
        "interests": ["Security", "Protection", "Technology", "Risk Management", "Problem Solving"]
    },
    {
        "career_id": "backend-dev-1",
        "title": "Backend Developer",
        "skills": ["Python", "Java", "Node.js", "SQL", "REST APIs", "Microservices", "Docker"],
        "interests": ["Backend", "Programming", "Technology", "APIs", "System Design"]
    },
    {
        "career_id": "full-stack-1",
        "title": "Full Stack Developer",
        "skills": ["JavaScript", "React", "Node.js", "Python", "SQL", "Docker", "REST APIs"],
        "interests": ["Web Development", "Full Stack", "Technology", "Programming", "Innovation"]
    },
    {
        "career_id": "qa-eng-1",
        "title": "QA Engineer",
        "skills": ["Testing", "Automation", "Python", "Selenium", "CI/CD", "Quality Assurance"],
        "interests": ["Quality", "Testing", "Automation", "Technology", "Problem Solving"]
    },
    {
        "career_id": "ai-eng-1",
        "title": "AI Engineer",
        "skills": ["Python", "Deep Learning", "TensorFlow", "PyTorch", "NLP", "Computer Vision", "ML"],
        "interests": ["AI", "Machine Learning", "Research", "Innovation", "Technology"]
    },
    {
        "career_id": "network-eng-1",
        "title": "Network Engineer",
        "skills": ["Networking", "TCP/IP", "Firewalls", "Load Balancing", "Linux", "Security"],
        "interests": ["Networking", "Infrastructure", "Technology", "Problem Solving"]
    },
    {
        "career_id": "sys-admin-1",
        "title": "Systems Administrator",
        "skills": ["Linux", "Windows Server", "Bash", "PowerShell", "Networking", "Monitoring"],
        "interests": ["Systems", "Infrastructure", "Technology", "Automation", "Problem Solving"]
    },
    {
        "career_id": "database-admin-1",
        "title": "Database Administrator",
        "skills": ["SQL", "PostgreSQL", "MySQL", "Database Design", "Performance Tuning", "Backup"],
        "interests": ["Databases", "Data", "Technology", "Optimization", "Infrastructure"]
    },
    {
        "career_id": "game-dev-1",
        "title": "Game Developer",
        "skills": ["Unity", "C#", "Game Design", "3D Graphics", "Programming", "Problem Solving"],
        "interests": ["Gaming", "Technology", "Creativity", "Entertainment", "Innovation"]
    },
    {
        "career_id": "blockchain-dev-1",
        "title": "Blockchain Developer",
        "skills": ["Solidity", "Blockchain", "Ethereum", "Smart Contracts", "Cryptography", "Web3"],
        "interests": ["Blockchain", "Cryptocurrency", "Technology", "Innovation", "Decentralization"]
    }
]

def train_model():
    """Train the content-based recommendation model"""
    print("Training career recommendation model...")

    # Create feature text for each career (lowercase for consistency)
    career_features = []
    for career in CAREERS_DATA:
        # Convert to lowercase for better matching
        skills_lower = [skill.lower() for skill in career["skills"]]
        interests_lower = [interest.lower() for interest in career["interests"]]
        feature_text = " ".join(skills_lower + interests_lower)
        career_features.append(feature_text)

    # Create and fit TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        lowercase=True,
        max_features=100,
        ngram_range=(1, 2)
    )

    career_vectors = vectorizer.fit_transform(career_features)

    # Prepare model data
    model = {
        "vectorizer": vectorizer,
        "career_vectors": career_vectors,
        "career_ids": [c["career_id"] for c in CAREERS_DATA],
        "version": "1.0.0",
        "trained_at": datetime.now().isoformat()
    }

    # Save model
    os.makedirs("models", exist_ok=True)
    model_path = "models/career_model.pkl"
    joblib.dump(model, model_path)

    print(f"✅ Model trained and saved to {model_path}")
    print(f"   - Version: {model['version']}")
    print(f"   - Careers: {len(model['career_ids'])}")
    print(f"   - Features: {career_vectors.shape[1]}")

    return model

if __name__ == "__main__":
    train_model()
