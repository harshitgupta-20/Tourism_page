import React, { useEffect, useState } from 'react';
import { getApprovedTours, createBooking } from '../api';
import type { Tour } from '../types';
import { useAuth } from '../AuthContext';
import '../styles/Tours.css';

const Tours: React.FC = () => {
  const [tours, setTours] = useState<Tour[]>([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');
  const { role } = useAuth();

  useEffect(() => {
    loadTours();
  }, []);

  const loadTours = async () => {
    try {
      const response = await getApprovedTours();
      setTours(response.data);
    } catch (error) {
      console.error('Failed to load tours', error);
    } finally {
      setLoading(false);
    }
  };

  const handleBook = async (tourId: number) => {
    try {
      await createBooking(tourId);
      setMessage('Booking successful!');
      setTimeout(() => setMessage(''), 3000);
    } catch (error: any) {
      setMessage(error.response?.data?.detail || 'Booking failed');
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="tours-container">
      <h2>Available Tours</h2>
      {message && <div className={`message ${message.includes('successful') ? 'success' : 'error'}`}>{message}</div>}
      <div className="tours-grid">
        {tours.map((tour) => (
          <div key={tour.id} className="tour-card">
            <h3>{tour.title}</h3>
            <p>{tour.description}</p>
            <p className="tour-price">${tour.price}</p>
            <p className="tour-status">Status: {tour.status}</p>
            {role === 'customer' && (
              <button
                onClick={() => handleBook(tour.id)}
                className="btn-book"
              >
                Book Now
              </button>
            )}
          </div>
        ))}
      </div>
      {tours.length === 0 && <p className="no-tours">No tours available at the moment.</p>}
    </div>
  );
};

export default Tours;
