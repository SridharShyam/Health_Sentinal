import React, { useState } from 'react';
import { api } from '../services/api';

const DietRecommendations = ({ patientId, region }) => {
  const [mealType, setMealType] = useState('lunch');
  const [loading, setLoading] = useState(false);
  const [recommendations, setRecommendations] = useState(null);
  const [error, setError] = useState(null);

  const fetchDiet = async () => {
    if (!patientId) return;
    setLoading(true);
    setError(null);
    try {
      const data = await api.recommendDiet(patientId, region, mealType);
      setRecommendations(data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    } finally {
      setLoading(false);
    }
  };

  if (!patientId) {
    return (
      <div className="glass-panel" style={{ textAlign: 'center', padding: '60px' }}>
        <h2 style={{ color: 'var(--warning)' }}>⚠️ Assessment Required</h2>
        <p style={{ color: 'var(--text-muted)' }}>Please complete the Patient Risk Assessment first to receive personalized diet recommendations.</p>
      </div>
    );
  }

  return (
    <div className="animate-fade-in">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <h1>Diet Recommendations</h1>
        <div style={{ display: 'flex', gap: '16px', alignItems: 'center' }}>
          <select className="form-control" style={{ width: '200px' }} value={mealType} onChange={e => setMealType(e.target.value)}>
            <option value="breakfast">Breakfast</option>
            <option value="lunch">Lunch</option>
            <option value="dinner">Dinner</option>
            <option value="snack">Snack</option>
          </select>
          <button className="btn btn-primary" onClick={fetchDiet} disabled={loading}>
            {loading ? 'Finding...' : 'Get Recommendations'}
          </button>
        </div>
      </div>

      {error && <div className="glass-panel" style={{ color: 'var(--danger)', marginBottom: '24px' }}>{error}</div>}

      {recommendations && (
        <div className="animate-fade-in">
          <h3 style={{ marginBottom: '20px' }}>Recommended for {mealType.charAt(0).toUpperCase() + mealType.slice(1)}</h3>
          
          <div className="grid grid-cols-2">
            {recommendations.recommended_foods.map((food, idx) => (
              <div key={idx} className="glass-card" style={{ borderLeft: '4px solid var(--success)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                  <h4 style={{ margin: 0, fontSize: '1.2rem' }}>{food.name}</h4>
                  <span className="badge badge-healthy">Recommended</span>
                </div>
                
                <div style={{ marginTop: '16px', display: 'flex', gap: '16px', flexWrap: 'wrap' }}>
                  {Object.entries(food.nutritional_summary).map(([key, val]) => (
                    <div key={key} style={{ background: 'rgba(0,0,0,0.2)', padding: '8px 12px', borderRadius: '8px', fontSize: '0.8rem' }}>
                      <div style={{ color: 'var(--text-muted)', marginBottom: '4px' }}>{key.replace('_', ' ').toUpperCase()}</div>
                      <div style={{ fontWeight: 'bold' }}>{val}</div>
                    </div>
                  ))}
                </div>
                
                <div style={{ marginTop: '16px' }}>
                  <p style={{ fontSize: '0.9rem', color: 'var(--success)' }}>
                    ✓ {food.why_these_foods.join(', ')}
                  </p>
                </div>
              </div>
            ))}
          </div>

          {recommendations.avoided_foods?.length > 0 && (
            <div style={{ marginTop: '40px' }}>
              <h3 style={{ color: 'var(--danger)', marginBottom: '16px' }}>Foods to Avoid</h3>
              <div className="glass-panel" style={{ background: 'rgba(239, 68, 68, 0.05)', borderColor: 'rgba(239, 68, 68, 0.2)' }}>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
                  {recommendations.avoided_foods.map((f, i) => (
                    <span key={i} className="badge" style={{ background: 'rgba(239, 68, 68, 0.2)', color: '#FCA5A5' }}>
                      ✕ {f}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default DietRecommendations;
