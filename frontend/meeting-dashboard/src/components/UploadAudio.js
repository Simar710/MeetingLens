import React, { useState } from 'react';
import { Button, Typography, CircularProgress, TextField } from '@mui/material';
import axios from 'axios';

const UploadAudio = () => {
  const [file, setFile] = useState(null);
  const [meetingId, setMeetingId] = useState('');
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState('');
  const [error, setError] = useState('');

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const handleMeetingIdChange = (event) => {
    setMeetingId(event.target.value);
  };

  const handleUpload = async () => {
    if (!file || !meetingId) {
      setError('Please provide both an audio file and a meeting ID.');
      return;
    }

    setError('');
    setLoading(true);
    setSummary('');

    try {
      // Step 1: Upload the audio file
      const formData = new FormData();
      formData.append('audio', file);

      await axios.post('http://localhost:7071/api/UploadAudio', formData);

      // Step 2: Fetch the summarized transcript
      const response = await axios.post('http://localhost:7071/api/SummarizeTranscript', {
        meeting_id: meetingId,
      });

      setSummary(response.data);
    } catch (err) {
      setError('An error occurred while processing the audio file.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <Typography variant="body1" gutterBottom>
        Upload an audio file and provide a meeting ID to get a summarized transcript.
      </Typography>
      <input type="file" accept="audio/*" onChange={handleFileChange} />
      <TextField
        label="Meeting ID"
        variant="outlined"
        fullWidth
        margin="normal"
        value={meetingId}
        onChange={handleMeetingIdChange}
      />
      <Button variant="contained" color="primary" onClick={handleUpload} disabled={loading}>
        {loading ? <CircularProgress size={24} /> : 'Upload and Summarize'}
      </Button>
      {error && (
        <Typography color="error" variant="body2" gutterBottom>
          {error}
        </Typography>
      )}
      {summary && (
        <Typography variant="body1" gutterBottom>
          <strong>Summary:</strong> {summary}
        </Typography>
      )}
    </div>
  );
};

export default UploadAudio;