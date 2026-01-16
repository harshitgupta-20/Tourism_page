import React, { useEffect, useState } from 'react';
import { getPendingTours, approveTour, rejectTour } from '../api';
import { Tour } from '../types';
import '../styles/AdminTours.css';

const AdminTours: React.FC = () => {
  const [tours, setTours] = useState<Tour[]>([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  useEffect(() => {
    loadTours();
  }, []);

  const loadTours = async () => {
    try {
      const response = await getPendingTours();
      setTours(response.data);
    } catch (error) {
      console.error('Failed to load tours', error);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (id: number) => {
    try {
      await approveTour(id);
      setMessage('Tour approved successfully');
      loadTours();
    } catch (error: any) {
      setMessage(error.response?.data?.detail || 'Failed to approve tour');
    }
  };

  const handleReject = async (id: number) => {
    try {
      await rejectTour(id);
      setMessage('Tour rejected successfully');
      loadTours();
    } catch (error: any) {
      setMessage(error.response?.data?.detail || 'Failed to reject tour');
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="admin-container">
      <h2>Pending Tours</h2>
      {message && <div className="message success">{message}</div>}
      {tours.length === 0 ? (
        <p className="no-tours">No pending tours to review.</p>
      ) : (
        <div className="tours-grid">
          {tours.map((tour) => (
            <div key={tour.id} className="tour-card">
              <h3>{tour.title}</h3>
              <p>{tour.description}</p>
              <p className="tour-price">${tour.price}</p>
              <p className="tour-provider">Provider ID: {tour.provider_id}</p>
              <p className="tour-status">Status: {tour.status}</p>
              <div className="tour-actions">
                <button
                  onClick={() => handleApprove(tour.id)}
                  className="btn-approve"
                >
                  Approve
                </button>
                <button
                  onClick={() => handleReject(tour.id)}
                  className="btn-reject"
                >
                  Reject
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default AdminTours;
