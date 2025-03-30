import React, { useState } from 'react';
import { Button, Typography, TextField, CircularProgress } from '@mui/material';
import axios from 'axios';

const AnalyzeText = () => {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    if (!text) {
      setError('Please enter some text to analyze.');
      return;
    }

    setError('');
    setLoading(true);
    setResult('');

    try {
      const response = await axios.post('http://localhost:7071/api/AnalyzeText', { text });
      setResult(response.data);
    } catch (err) {
      setError('An error occurred while analyzing the text.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <Typography variant="body1" gutterBottom>
        Enter text to analyze for key insights and action items.
      </Typography>
      <TextField
        label="Text to Analyze"
        variant="outlined"
        fullWidth
        multiline
        rows={4}
        value={text}
        onChange={(e) => setText(e.target.value)}
        margin="normal"
      />
      <Button variant="contained" color="primary" onClick={handleAnalyze} disabled={loading}>
        {loading ? <CircularProgress size={24} /> : 'Analyze Text'}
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

export default AnalyzeText;