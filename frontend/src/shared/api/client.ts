import axios from 'axios';
import { QueryClient } from '@tanstack/react-query';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// React Query client
export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      gcTime: 1000 * 60 * 10, // 10 minutes
      retry: 1,
    },
  },
});

const client = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  timeout: 300000, // 5 минут для больших файлов
  headers: {
    'Content-Type': 'application/json',
  },
});

// Интерцептор для обработки ошибок
client.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 413) {
      return Promise.reject(new Error('Файл слишком большой'));
    }
    if (error.response?.status === 400) {
      return Promise.reject(new Error(error.response?.data?.detail || 'Ошибка валидации'));
    }
    if (error.response?.status === 404) {
      return Promise.reject(new Error('Ресурс не найден'));
    }
    if (error.response?.status === 500) {
      return Promise.reject(new Error('Ошибка сервера'));
    }
    return Promise.reject(error);
  },
);

export default client;

