import React, { useState } from 'react';
import { api } from '../services/api';

const RiskAssessment = ({ setPatientId, region, setRegion, setPatientContext }) => {
  const [formData, setFormData] = useState({
    age: 45, sex: 'Male', weight: 75, height: 170,
    systolic_bp: 120, diastolic_bp: 80, glucose_fasting: 95, hba1c: 5.5, total_cholesterol: 180,
    egfr: 95, alt: 25, ast: 25, smoking_status: 'Never'
  });
  
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      const bmi = formData.weight / Math.pow(formData.height / 100, 2);
      
      const payload = {
        ...formData,
        sex: formData.sex === 'Male' ? 1 : 0,
        region,
        bmi,
        smoking_status: ['Never', 'Former', 'Current'].indexOf(formData.smoking_status)
      };
      
      const res = await api.assessPatient(payload);
      setResults(res.disease_risks);
      setPatientId(res.patient_id);
      
      if (setPatientContext) {
        setPatientContext(res.disease_risks);
      }
    } catch (err) {
      setError(err.response?.data?.detail || err.response?.data?.message || err.message || 'Failed to connect to backend');
    } finally {
      setLoading(false);
    }
  };

  const getSeverityColor = (sev) => {
    switch(sev) {
      case 'Healthy': return '#34D399';
      case 'Mild': return '#FBBF24';
      case 'Moderate': return '#FB923C';
      case 'Severe': return '#F87171';
      default: return '#94A3B8';
    }
  };

  return (
    <div className="animate-fade-in">
      <h1>Patient Risk Assessment</h1>
      
      <div className="glass-panel" style={{ marginBottom: '40px' }}>
        <form onSubmit={handleSubmit}>
          <div className="grid grid-cols-3">
            <div>
              <h3>Demographics</h3>
              <div className="form-group">
                <label>Age</label>
                <input type="number" className="form-control" name="age" value={formData.age} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Sex</label>
                <select className="form-control" name="sex" value={formData.sex} onChange={handleChange}>
                  <option>Male</option><option>Female</option>
                </select>
              </div>
              <div className="form-group">
                <label>Region</label>
                <select className="form-control" value={region} onChange={e => setRegion(e.target.value)}>
                  <option>Pan_India</option><option>South_India</option><option>North_India</option>
                </select>
              </div>
              <div className="form-group">
                <label>Weight (kg)</label>
                <input type="number" className="form-control" name="weight" value={formData.weight} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Height (cm)</label>
                <input type="number" className="form-control" name="height" value={formData.height} onChange={handleChange} />
              </div>
            </div>
            
            <div>
              <h3>Vital Signs & Metabolic</h3>
              <div className="form-group">
                <label>Systolic BP</label>
                <input type="number" className="form-control" name="systolic_bp" value={formData.systolic_bp} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Diastolic BP</label>
                <input type="number" className="form-control" name="diastolic_bp" value={formData.diastolic_bp} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Fasting Glucose</label>
                <input type="number" className="form-control" name="glucose_fasting" value={formData.glucose_fasting} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>HbA1c</label>
                <input type="number" step="0.1" className="form-control" name="hba1c" value={formData.hba1c} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Total Cholesterol</label>
                <input type="number" className="form-control" name="total_cholesterol" value={formData.total_cholesterol} onChange={handleChange} />
              </div>
            </div>
            
            <div>
              <h3>Organ Function</h3>
              <div className="form-group">
                <label>eGFR</label>
                <input type="number" step="0.1" className="form-control" name="egfr" value={formData.egfr} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>ALT</label>
                <input type="number" className="form-control" name="alt" value={formData.alt} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>AST</label>
                <input type="number" className="form-control" name="ast" value={formData.ast} onChange={handleChange} />
              </div>
              <div className="form-group">
                <label>Smoking</label>
                <select className="form-control" name="smoking_status" value={formData.smoking_status} onChange={handleChange}>
                  <option>Never</option><option>Former</option><option>Current</option>
                </select>
              </div>
            </div>
          </div>
          
          <div style={{ marginTop: '24px', display: 'flex', justifyContent: 'flex-end' }}>
            <button type="submit" className="btn btn-primary" disabled={loading}>
              {loading ? 'Analyzing...' : 'Assess Now'}
            </button>
          </div>
        </form>
      </div>

      {error && <div className="glass-panel" style={{ color: 'var(--danger)', marginBottom: '24px' }}>{error}</div>}

      {results && (
        <div className="animate-fade-in">
          <h2 style={{ marginBottom: '24px' }}>Disease Risks</h2>
          <div className="grid grid-cols-4">
            {Object.entries(results).map(([disease, info]) => {
              const color = getSeverityColor(info.severity);
              const probPercent = (info.risk_probability * 100).toFixed(1);
              
              return (
                <div key={disease} className="glass-card">
                  <h3 style={{ textTransform: 'capitalize', fontSize: '1.1rem', marginBottom: '12px' }}>{disease}</h3>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>Severity</span>
                    <span className={`badge badge-${info.severity.toLowerCase()}`}>{info.severity}</span>
                  </div>
                  
                  <div style={{ marginTop: '16px' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
                      <span>Risk Probability</span>
                      <span>{probPercent}%</span>
                    </div>
                    <div className="progress-bar-bg">
                      <div className="progress-bar-fill" style={{ width: `${probPercent}%`, background: color }}></div>
                    </div>
                  </div>
                  
                  <div style={{ marginTop: '16px', fontSize: '0.85rem', color: 'var(--text-muted)' }}>
                    <details>
                      <summary style={{ cursor: 'pointer', outline: 'none' }}>Why this prediction?</summary>
                      <p style={{ marginTop: '8px', lineHeight: '1.4' }}>{info.severity_explanation}</p>
                    </details>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

export default RiskAssessment;
