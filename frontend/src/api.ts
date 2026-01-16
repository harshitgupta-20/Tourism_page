import axios from 'axios';
import type { SignupData, LoginData, AuthResponse, Tour, Booking, User } from './types';

const API_URL = 'http://127.0.0.1:8002';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Authentication
export const signup = (data: SignupData) => 
  api.post<User>('/signup', data);

export const login = async (data: LoginData): Promise<AuthResponse> => {
  const formData = new FormData();
  formData.append('username', data.username);
  formData.append('password', data.password);
  
  const response = await api.post<AuthResponse>('/login', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
  return response.data;
};

// Tours
export const getAllTours = () => 
  api.get<Tour[]>('/tours/');

export const getApprovedTours = () => 
  api.get<Tour[]>('/tours/approved');

export const getTourById = (id: number) => 
  api.get<Tour>(`/tours/${id}`);

// Provider Tours
export const createTour = (data: { title: string; description: string; price: number }) => 
  api.post<Tour>('/providers/tours', data);

export const getMyTours = () => 
  api.get<Tour[]>('/providers/my-tours');

export const updateTour = (id: number, data: { title: string; description: string; price: number }) => 
  api.put<Tour>(`/providers/tours/${id}`, data);

export const deleteTour = (id: number) => 
  api.delete(`/providers/tours/${id}`);

export const getProviderBookings = () => 
  api.get<Booking[]>('/providers/my-bookings');

// Bookings
export const createBooking = (tour_id: number) => 
  api.post<Booking>('/bookings/', { tour_id });

export const getMyBookings = () => 
  api.get<Booking[]>('/bookings/my-bookings');

export const cancelBooking = (id: number) => 
  api.delete(`/bookings/${id}`);

// Admin
export const getPendingTours = () => 
  api.get<Tour[]>('/admin/tours/pending');

export const getApprovedToursAdmin = () => 
  api.get<Tour[]>('/admin/tours/approved');

export const getRejectedTours = () => 
  api.get<Tour[]>('/admin/tours/rejected');

export const approveTour = (id: number) => 
  api.post(`/admin/tours/${id}/approve`);

export const rejectTour = (id: number) => 
  api.post(`/admin/tours/${id}/reject`);

export const getAllBookings = () => 
  api.get<Booking[]>('/admin/bookings');

export default api;
