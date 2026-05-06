import axios from 'axios';
import { getFastApiUrl } from '../utils/helpers';

const api = axios.create();

// 认证 API
export const authAPI = {
  login: (username, password) => 
    axios.post(getFastApiUrl(`/auth/login?username=${username}&password=${password}`)),
  register: (username, password) => 
    axios.post(getFastApiUrl(`/auth/register?username=${username}&password=${password}`)),
  getHistory: (token) => 
    axios.get(getFastApiUrl('/history'), { headers: { Authorization: `Bearer ${token}` } }),
};

// 翻译 API
export const translateAPI = {
  translateFile: (formData, token) => 
    axios.post(getFastApiUrl('/workflow/translate-file'), formData, {
      headers: { 
        "Content-Type": "multipart/form-data",
        ...(token && { Authorization: `Bearer ${token}` })
      },
      timeout: 600000
    }),
  analyzeFile: (formData, token) => 
    axios.post(getFastApiUrl('/agent/analyze'), formData, {
      headers: { 
        "Content-Type": "multipart/form-data",
        ...(token && { Authorization: `Bearer ${token}` })
      },
      timeout: 600000
    }),
  chatWithDoc: (formData, token) => 
    axios.post(getFastApiUrl('/agent/chat'), formData, {
      headers: { 
        "Content-Type": "multipart/form-data",
        ...(token && { Authorization: `Bearer ${token}` })
      },
      timeout: 600000
    }),
  translateImage: (formData, token) => 
    axios.post(getFastApiUrl('/image/translate'), formData, {
      headers: { 
        "Content-Type": "multipart/form-data",
        ...(token && { Authorization: `Bearer ${token}` })
      },
      timeout: 60000
    }),
};