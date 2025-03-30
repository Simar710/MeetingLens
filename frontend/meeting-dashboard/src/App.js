import React from 'react';
import { Container, Typography, Box, Grid, Paper } from '@mui/material';
import UploadAudio from './components/UploadAudio';
import UploadImage from './components/UploadImage';
import AnalyzeText from './components/AnalyzeText';
import ProcessMeeting from './components/ProcessMeeting';
import './App.css';

const App = () => {
  return (
    <Container maxWidth="lg">
      <Box my={4}>
        <Typography variant="h3" component="h1" gutterBottom align="center">
          AI-Powered Meeting Assistant
        </Typography>
        <Typography variant="subtitle1" align="center" gutterBottom>
          Enhance your meeting productivity with AI-powered tools for transcription, summarization, and analysis.
        </Typography>
      </Box>

      <Grid container spacing={4}>
        {/* Upload Audio Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} style={{ padding: '20px' }}>
            <Typography variant="h5" gutterBottom>
              Upload Audio
            </Typography>
            <Typography variant="body2" gutterBottom>
              Upload an audio file to transcribe and summarize your meeting.
            </Typography>
            <UploadAudio />
          </Paper>
        </Grid>

        {/* Upload Image Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} style={{ padding: '20px' }}>
            <Typography variant="h5" gutterBottom>
              Upload Image
            </Typography>
            <Typography variant="body2" gutterBottom>
              Upload an image to extract text and analyze its content.
            </Typography>
            <UploadImage />
          </Paper>
        </Grid>

        {/* Analyze Text Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} style={{ padding: '20px' }}>
            <Typography variant="h5" gutterBottom>
              Analyze Text
            </Typography>
            <Typography variant="body2" gutterBottom>
              Analyze meeting notes or text for key insights and action items.
            </Typography>
            <AnalyzeText />
          </Paper>
        </Grid>

        {/* Process Meeting Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} style={{ padding: '20px' }}>
            <Typography variant="h5" gutterBottom>
              Process Meeting
            </Typography>
            <Typography variant="body2" gutterBottom>
              Process meeting data to generate summaries and action items.
            </Typography>
            <ProcessMeeting />
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
};

export default App;