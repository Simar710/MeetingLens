import React, { useState } from 'react';
import { Button, Typography, CircularProgress } from '@mui/material';
import axios from 'axios';

const UploadImage = () => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');
  const [error, setError] = useState('');

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please upload an image file.');
      return;
    }

    setError('');
    setLoading(true);
    setResult('');

    try {
      const formData = new FormData();
      formData.append('image', file);

      const response = await axios.post('http://localhost:7071/api/UploadImage', formData);
      setResult(response.data);
    } catch (err) {
      setError('An error occurred while processing the image.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <Typography variant="body1" gutterBottom>
        Upload an image to extract text and analyze its content.
      </Typography>
      <input type="file" accept="image/*" onChange={handleFileChange} />
      <Button variant="contained" color="primary" onClick={handleUpload} disabled={loading}>
        {loading ? <CircularProgress size={24} /> : 'Upload and Analyze'}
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

export default UploadImage;