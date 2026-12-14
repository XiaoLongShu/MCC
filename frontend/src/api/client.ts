
import axios from 'axios'

export const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器：统一处理身份认证
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('mcc_access_token')

  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }

  return config
})

// 响应拦截器：统一处理 API 错误
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      console.warn('MCC: Authentication required.')
    }

    return Promise.reject(error)
  },
)
