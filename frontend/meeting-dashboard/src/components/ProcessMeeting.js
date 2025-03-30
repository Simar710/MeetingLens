import React, { useState } from 'react';
import { Button, Typography, CircularProgress } from '@mui/material';
import axios from 'axios';

const ProcessMeeting = () => {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');
  const [error, setError] = useState('');

  const handleProcess = async () => {
    setError('');
    setLoading(true);
    setResult('');

    try {
      const response = await axios.post('http://localhost:7071/api/ProcessMeeting');
      setResult(response.data);
    } catch (err) {
      setError('An error occurred while processing the meeting data.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <Typography variant="body1" gutterBottom>
        Process meeting data to generate summaries and action items.
      </Typography>
      <Button variant="contained" color="primary" onClick={handleProcess} disabled={loading}>
        {loading ? <CircularProgress size={24} /> : 'Process Meeting'}
      </Button>
      {error && (
        <Typography color="error" variant="body2" gutterBottom>
          {error}
        </Typography>
      )}
      {result && (
        <Typography variant="body1" gutterBottom>
          <strong>Result:</strong> {result}
        </Typography>
      )}
    </div>
  );
};

export default ProcessMeeting;