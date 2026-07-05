import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, NavLink } from 'react-router-dom';
import RiskAssessment from './pages/RiskAssessment';
import DietRecommendations from './pages/DietRecommendations';
import MealPlan from './pages/MealPlan';
import Dashboard from './pages/Dashboard';
import AIChat from './components/AIChat';

function App() {
  const [patientId, setPatientId] = useState(null);
  const [region, setRegion] = useState('Pan_India');
  const [patientContext, setPatientContext] = useState(null);

  return (
    <Router>
      <div className="app-container">
        <aside className="sidebar">
          <div style={{ marginBottom: '32px' }}>
            <h2 style={{ background: 'linear-gradient(to right, #0D9488, #FF7F50)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
              Health Sentinel
            </h2>
            <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Multi-Disease Risk Assessment</p>
          </div>
          
          <nav style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
            <NavLink to="/" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
              Patient Assessment
            </NavLink>
            <NavLink to="/diet" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
              Diet Recommendations
            </NavLink>
            <NavLink to="/meal-plan" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
              Daily Meal Plan
            </NavLink>
            <NavLink to="/dashboard" className={({isActive}) => isActive ? "nav-link active" : "nav-link"}>
              Performance Dashboard
            </NavLink>
          </nav>

          {patientId && (
            <div className="glass-card" style={{ marginTop: 'auto', padding: '16px' }}>
              <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)', marginBottom: '4px' }}>Active Patient</p>
              <p style={{ fontSize: '0.9rem', fontWeight: 600, wordBreak: 'break-all' }}>{patientId}</p>
              <p style={{ fontSize: '0.8rem', color: 'var(--secondary)', marginTop: '8px' }}>Region: {region}</p>
            </div>
          )}
        </aside>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<RiskAssessment setPatientId={setPatientId} region={region} setRegion={setRegion} setPatientContext={setPatientContext} />} />
            <Route path="/diet" element={<DietRecommendations patientId={patientId} region={region} />} />
            <Route path="/meal-plan" element={<MealPlan patientId={patientId} region={region} />} />
            <Route path="/dashboard" element={<Dashboard />} />
          </Routes>
        </main>
        
        <AIChat patientContext={patientContext} />
      </div>
    </Router>
  );
}

export default App;
