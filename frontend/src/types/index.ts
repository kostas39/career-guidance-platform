export interface UserProfile {
  userId: string
  name: string
  skills: string[]
  interests: string[]
  educationLevel: string
  studyField: string
  workEnvironment: string
  careerValues: string[]
  preferredIndustries: string[]
}

export interface CareerRecommendation {
  career_id: string
  title: string
  description: string
  required_skills: string[]
  average_salary: string | null
  growth_rate: string | null
  match_score: number
  matching_skills: string[]
}

export interface RoadmapPhase {
  phase: string
  title: string
  steps: string[]
}

export interface Certification {
  name: string
  provider: string
  level: 'Beginner' | 'Associate' | 'Professional' | 'Expert'
  free: boolean
}

export interface Career {
  career_id: string
  title: string
  description: string
  required_skills: string[]
  preferred_education: string
  average_salary: string | null
  growth_rate: string | null
  industry: string
  roadmap: RoadmapPhase[]
  certifications: Certification[]
}

export interface RecommendationRequest {
  user_id: string
  skills: string[]
  interests: string[]
  top_n: number
}

export interface SkillsResponse {
  skills: string[]
}
