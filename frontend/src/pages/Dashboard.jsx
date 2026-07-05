import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { api } from '../services/api';

const Dashboard = () => {
  const [metrics, setMetrics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const data = await api.getModelPerformance();
        if (data.status === 'error') {
          setError(data.message);
        } else {
          // Transform for Recharts
          const chartData = Object.entries(data).map(([disease, m]) => ({
            name: disease.charAt(0).toUpperCase() + disease.slice(1),
            auc: parseFloat(m.roc_auc.toFixed(3)),
            f1: parseFloat(m.f1.toFixed(3)),
            severity_f1: parseFloat(m.severity_f1_weighted.toFixed(3))
          }));
          setMetrics(chartData);
        }
      } catch (err) {
        setError('Failed to load metrics. Ensure pipeline has been run and API is active.');
      } finally {
        setLoading(false);
      }
    };
    
    fetchMetrics();
  }, []);

  if (loading) return <div style={{ padding: '40px' }}>Loading metrics...</div>;
  if (error) return <div className="glass-panel" style={{ color: 'var(--danger)' }}>{error}</div>;

  return (
    <div className="animate-fade-in">
      <h1>Model Performance Dashboard</h1>
      
      <div className="glass-panel" style={{ marginBottom: '32px' }}>
        <h3>ROC-AUC by Disease</h3>
        <p style={{ color: 'var(--text-muted)', marginBottom: '24px', fontSize: '0.9rem' }}>
          Area Under the Receiver Operating Characteristic Curve (higher is better, max 1.0)
        </p>
        <div style={{ width: '100%', height: '400px' }}>
          <ResponsiveContainer>
            <BarChart data={metrics} margin={{ top: 20, right: 30, left: 20, bottom: 50 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
              <XAxis dataKey="name" stroke="#94A3B8" angle={-45} textAnchor="end" />
              <YAxis domain={[0, 1]} stroke="#94A3B8" />
              <Tooltip 
                contentStyle={{ background: 'rgba(15, 23, 42, 0.9)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }}
                itemStyle={{ color: '#fff' }}
              />
              <Bar dataKey="auc" fill="var(--primary)" radius={[4, 4, 0, 0]} name="ROC-AUC Score" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
      
      <div className="glass-panel">
        <h3>Detailed Metrics</h3>
        <div style={{ overflowX: 'auto', marginTop: '16px' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-light)' }}>
                <th style={{ padding: '12px', color: 'var(--text-muted)' }}>Disease</th>
                <th style={{ padding: '12px', color: 'var(--text-muted)' }}>ROC-AUC</th>
                <th style={{ padding: '12px', color: 'var(--text-muted)' }}>Binary F1</th>
                <th style={{ padding: '12px', color: 'var(--text-muted)' }}>Severity F1 (Weighted)</th>
              </tr>
            </thead>
            <tbody>
              {metrics?.map((m) => (
                <tr key={m.name} style={{ borderBottom: '1px solid rgba(255,255,255,0.05)' }}>
                  <td style={{ padding: '12px', fontWeight: 500 }}>{m.name}</td>
                  <td style={{ padding: '12px' }}>{m.auc}</td>
                  <td style={{ padding: '12px' }}>{m.f1}</td>
                  <td style={{ padding: '12px' }}>{m.severity_f1}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
