import axios from 'axios'

const API = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 120000
})

export const searchResearchPapers = async (payload) => {
  const response = await API.post('/research', payload)
  return response.data
}
