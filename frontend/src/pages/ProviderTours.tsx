import React, { useEffect, useState } from 'react';
import { getMyTours, createTour, updateTour, deleteTour } from '../api';
import type { Tour } from '../types';
import '../styles/ProviderTours.css';

const ProviderTours: React.FC = () => {
  const [tours, setTours] = useState<Tour[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingTour, setEditingTour] = useState<Tour | null>(null);
  const [formData, setFormData] = useState({ title: '', description: '', price: 0 });
  const [message, setMessage] = useState('');

  useEffect(() => {
    loadTours();
  }, []);

  const loadTours = async () => {
    try {
      const response = await getMyTours();
      setTours(response.data);
    } catch (error) {
      console.error('Failed to load tours', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editingTour) {
        await updateTour(editingTour.id, formData);
        setMessage('Tour updated successfully');
      } else {
        await createTour(formData);
        setMessage('Tour created successfully');
      }
      setFormData({ title: '', description: '', price: 0 });
      setShowForm(false);
      setEditingTour(null);
      loadTours();
    } catch (error: any) {
      setMessage(error.response?.data?.detail || 'Operation failed');
    }
  };

  const handleEdit = (tour: Tour) => {
    setEditingTour(tour);
    setFormData({ title: tour.title, description: tour.description, price: tour.price });
    setShowForm(true);
  };

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this tour?')) {
      try {
        await deleteTour(id);
        setMessage('Tour deleted successfully');
        loadTours();
      } catch (error: any) {
        setMessage(error.response?.data?.detail || 'Failed to delete tour');
      }
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="provider-container">
      <div className="provider-header">
        <h2>My Tours</h2>
        <button
          onClick={() => { setShowForm(!showForm); setEditingTour(null); setFormData({ title: '', description: '', price: 0 }); }}
          className="btn-create"
        >
          {showForm ? 'Cancel' : 'Create New Tour'}
        </button>
      </div>

      {message && <div className="message success">{message}</div>}

      {showForm && (
        <form onSubmit={handleSubmit} className="tour-form">
          <h3>{editingTour ? 'Edit Tour' : 'Create New Tour'}</h3>
          <div className="form-group">
            <label>Title:</label>
            <input
              type="text"
              value={formData.title}
              onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              required
            />
          </div>
          <div className="form-group">
            <label>Description:</label>
            <textarea
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              required
            />
          </div>
          <div className="form-group">
            <label>Price:</label>
            <input
              type="number"
              value={formData.price}
              onChange={(e) => setFormData({ ...formData, price: parseFloat(e.target.value) })}
              required
              min="0"
              step="0.01"
            />
          </div>
          <button type="submit" className="btn-submit">
            {editingTour ? 'Update Tour' : 'Create Tour'}
          </button>
        </form>
      )}

      <div className="tours-grid">
        {tours.map((tour) => (
          <div key={tour.id} className="tour-card">
            <h3>{tour.title}</h3>
            <p>{tour.description}</p>
            <p className="tour-price">${tour.price}</p>
            <p className={`tour-status status-${tour.status}`}>
              Status: {tour.status}
            </p>
            <div className="tour-actions">
              <button
                onClick={() => handleEdit(tour)}
                className="btn-edit"
              >
                Edit
              </button>
              <button
                onClick={() => handleDelete(tour.id)}
                className="btn-delete"
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>
      {tours.length === 0 && <p className="no-tours">You haven't created any tours yet.</p>}
    </div>
  );
};

export default ProviderTours;
