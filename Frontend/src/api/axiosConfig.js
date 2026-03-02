import axios from 'axios';

// Create axios instance with default configuration
const axiosInstance = axios.create({
  baseURL: 'http://localhost:5000',
  timeout: 30000, // 30 second timeout
  headers: {
    'Content-Type': 'application/json',
  }
});

// Response interceptor for better error handling
axiosInstance.interceptors.response.use(
  (response) => response,
  (error) => {
    if (!error.response) {
      // Network error
      console.error('Network Error:', error.message);
      return Promise.reject({
        message: 'Cannot connect to backend server. Make sure Flask is running on http://localhost:5000',
        originalError: error
      });
    }
    // Server responded with error status
    return Promise.reject(error);
  }
);

export default axiosInstance;
