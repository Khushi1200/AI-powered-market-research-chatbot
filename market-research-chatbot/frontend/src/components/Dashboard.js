import React, { useEffect, useState } from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
  CartesianGrid,
} from 'recharts';
import client from '../api';

export default function Dashboard() {
  const [summary, setSummary] = useState(null);

  useEffect(() => {
    client
      .get('/analytics/summary')
      .then((res) => setSummary(res.data))
      .catch((err) => console.error('Failed to load analytics', err));
  }, []);

  if (!summary) {
    return <p>Loading analytics...</p>;
  }

  return (
    <div>
      <h2 style={{ marginBottom: 20 }}>Analytics Dashboard</h2>

      <div className="dashboard-grid">
        <div className="stat-card">
          <div className="label">Total Conversations</div>
          <div className="value">{summary.total_conversations}</div>
        </div>
        <div className="stat-card">
          <div className="label">Total Messages</div>
          <div className="value">{summary.total_messages}</div>
        </div>
        <div className="stat-card">
          <div className="label">Categories Tracked</div>
          <div className="value">{summary.category_breakdown.length}</div>
        </div>
      </div>

      <div className="chart-card">
        <h3>Query Volume — Last 7 Days</h3>
        <ResponsiveContainer width="100%" height={250}>
          <LineChart data={summary.daily_query_trend}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" />
            <YAxis allowDecimals={false} />
            <Tooltip />
            <Line type="monotone" dataKey="count" stroke="#4F46E5" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-card">
        <h3>Queries by Category</h3>
        <ResponsiveContainer width="100%" height={250}>
          <BarChart data={summary.category_breakdown}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="category" />
            <YAxis allowDecimals={false} />
            <Tooltip />
            <Bar dataKey="count" fill="#4F46E5" radius={[6, 6, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
