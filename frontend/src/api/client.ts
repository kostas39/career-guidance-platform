import axios from 'axios'
import {
  Career,
  CareerRecommendation,
  RecommendationRequest,
  SkillsResponse,
  UserProfile,
} from '../types'

const API_URL = import.meta.env.VITE_API_URL || ''

const apiClient = axios.create({
  baseURL: API_URL,
  headers: { 'Content-Type': 'application/json' },
  timeout: 30000,
})

export const createUserProfile = async (profileData: UserProfile): Promise<UserProfile> => {
  const payload = {
    user_id: profileData.userId,
    name: profileData.name,
    skills: profileData.skills,
    interests: profileData.interests,
    education_level: profileData.educationLevel,
    preferred_industries: profileData.preferredIndustries ?? [],
  }
  const response = await apiClient.post('/api/users/profile', payload)
  return response.data
}

export const getUserProfile = async (userId: string): Promise<UserProfile> => {
  const response = await apiClient.get(`/api/users/${userId}`)
  return response.data
}

export const getRecommendations = async (
  requestData: RecommendationRequest
): Promise<CareerRecommendation[]> => {
  const response = await apiClient.post('/api/recommendations', requestData)
  return response.data
}

export const getAllCareers = async (industry?: string): Promise<Career[]> => {
  const params = industry ? { industry } : {}
  const response = await apiClient.get('/api/careers', { params })
  return response.data
}

export const getCareerDetails = async (careerId: string): Promise<Career> => {
  const response = await apiClient.get(`/api/careers/${careerId}`)
  return response.data
}

export const getAllSkills = async (): Promise<SkillsResponse> => {
  const response = await apiClient.get('/api/skills')
  return response.data
}

export default apiClient
