export interface User {
  id: number;
  username: string;
  email: string;
  role: 'customer' | 'admin' | 'provider';
}

export interface Tour {
  id: number;
  title: string;
  description: string;
  price: number;
  provider_id: number;
  admin_id?: number;
  status: 'pending' | 'approved' | 'rejected';
}

export interface Booking {
  id: number;
  customer_id: number;
  tour_id: number;
  total_price: number;
  status: 'pending' | 'confirmed' | 'cancelled';
}

export interface SignupData {
  username: string;
  email: string;
  password: string;
  role: 'customer' | 'admin' | 'provider';
}

export interface LoginData {
  username: string;
  password: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
}
