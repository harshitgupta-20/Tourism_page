import React, { useEffect, useState } from 'react';
import { getMyBookings, cancelBooking } from '../api';
import '../styles/MyBookings.css';
import type { Booking } from '../types';

const MyBookings: React.FC = () => {
  const [bookings, setBookings] = useState<Booking[]>([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  useEffect(() => {
    loadBookings();
  }, []);

  const loadBookings = async () => {
    try {
      const response = await getMyBookings();
      setBookings(response.data);
    } catch (error) {
      console.error('Failed to load bookings', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCancel = async (id: number) => {
    if (window.confirm('Are you sure you want to cancel this booking?')) {
      try {
        await cancelBooking(id);
        setMessage('Booking cancelled successfully');
        loadBookings();
      } catch (error: any) {
        setMessage(error.response?.data?.detail || 'Failed to cancel booking');
      }
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="bookings-container">
      <h2>My Bookings</h2>
      {message && <div className="message success">{message}</div>}
      {bookings.length === 0 ? (
        <p className="no-bookings">You don't have any bookings yet.</p>
      ) : (
        <table className="bookings-table">
          <thead>
            <tr>
              <th>Booking ID</th>
              <th>Tour ID</th>
              <th>Price</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {bookings.map((booking) => (
              <tr key={booking.id}>
                <td>{booking.id}</td>
                <td>{booking.tour_id}</td>
                <td>${booking.total_price}</td>
                <td>
                  <span className={`status-badge status-${booking.status}`}>
                    {booking.status}
                  </span>
                </td>
                <td>
                  {booking.status !== 'cancelled' && (
                    <button
                      onClick={() => handleCancel(booking.id)}
                      className="btn-cancel"
                    >
                      Cancel
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
};

export default MyBookings;
