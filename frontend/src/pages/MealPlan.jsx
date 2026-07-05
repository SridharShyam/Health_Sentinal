import React, { useState, useEffect } from 'react';
import { api } from '../services/api';

const MealPlan = ({ patientId, region }) => {
  const [loading, setLoading] = useState(false);
  const [plan, setPlan] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (patientId) {
      generatePlan();
    }
  }, [patientId, region]);

  const generatePlan = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.getDailyPlan(patientId, region);
      setPlan(data);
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
        <p style={{ color: 'var(--text-muted)' }}>Please complete the Patient Risk Assessment first to generate a daily meal plan.</p>
      </div>
    );
  }

  return (
    <div className="animate-fade-in">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <h1>Daily Meal Plan</h1>
        <button className="btn btn-primary" onClick={generatePlan} disabled={loading}>
          {loading ? 'Generating...' : 'Refresh Plan'}
        </button>
      </div>

      {error && <div className="glass-panel" style={{ color: 'var(--danger)', marginBottom: '24px' }}>{error}</div>}

      {plan && (
        <div className="grid grid-cols-1">
          {Object.entries(plan).map(([mealType, details]) => (
            <div key={mealType} className="glass-panel" style={{ display: 'flex', gap: '32px' }}>
              <div style={{ width: '150px', borderRight: '1px solid var(--border-light)' }}>
                <h3 style={{ textTransform: 'capitalize', color: 'var(--primary)', margin: 0 }}>
                  {mealType.replace(/\d+/, '')}
                </h3>
              </div>
              
              <div style={{ flex: 1 }}>
                {details.recommended_foods.length > 0 ? (
                  <ul style={{ listStyle: 'none', padding: 0, margin: 0, display: 'flex', flexDirection: 'column', gap: '12px' }}>
                    {details.recommended_foods.map((food, idx) => (
                      <li key={idx} style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                        <span style={{ color: 'var(--success)', fontSize: '1.2rem' }}>•</span>
                        <span style={{ fontSize: '1.1rem', fontWeight: 500 }}>{food.name}</span>
                        <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', background: 'rgba(255,255,255,0.05)', padding: '2px 8px', borderRadius: '12px' }}>
                          {food.nutritional_summary.calories_kcal} kcal
                        </span>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p style={{ color: 'var(--text-muted)' }}>No suitable options found matching constraints.</p>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default MealPlan;
