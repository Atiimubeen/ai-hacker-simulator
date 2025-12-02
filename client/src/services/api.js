// client/src/services/api.js
import axios from 'axios';

// Backend API base URL
const API_BASE_URL = 'http://127.0.0.1:5000';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 60000, // 60 seconds timeout for analysis
});

// API service object
const api = {
  // Health check
  healthCheck: async () => {
    try {
      const response = await apiClient.get('/health');
      return response.data;
    } catch (error) {
      console.error('Health check failed:', error);
      throw error;
    }
  },

  // Get OWASP Top 10 info
  getOwaspInfo: async () => {
    try {
      const response = await apiClient.get('/owasp-info');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch OWASP info:', error);
      throw error;
    }
  },

  // Analyze URL (main feature)
  analyzeUrl: async (url) => {
    try {
      const response = await apiClient.post('/analyze', { url });
      return response.data;
    } catch (error) {
      console.error('Analysis failed:', error);
      throw error;
    }
  },
};

export default api;
