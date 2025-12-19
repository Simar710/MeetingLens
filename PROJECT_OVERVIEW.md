# MeetingLens - Project Overview

## Table of Contents
1. [Project Description](#project-description)
2. [Technology Stack](#technology-stack)
3. [Architecture](#architecture)
4. [Generative AI Integration](#generative-ai-integration)
5. [Key Features](#key-features)
6. [How Different Technologies Work Together](#how-different-technologies-work-together)

---

## Project Description

**MeetingLens** is an AI-powered meeting assistant application designed to enhance virtual meetings and improve productivity. The project combines real-time audio transcription, text analysis, image OCR, and meeting summarization capabilities using Azure cloud services and generative AI.

The application serves two main purposes:
1. **Real-time Meeting Enhancement**: Provides 3D avatar integration with real-time lip-syncing for virtual meetings
2. **Meeting Intelligence**: Processes meeting data (audio, images, text) to extract insights, generate summaries, and identify action items

---

## Technology Stack

### Frontend Technologies

#### 1. **React (v19.0.0)**
- **Purpose**: Primary UI framework for building interactive user interfaces
- **Usage**: Powers both the main meeting interface and the dashboard application
- **Location**: 
  - `/frontend/meeting-dashboard/` - Main dashboard application
  - `/frontend/` - Meeting interface with WebRTC

#### 2. **Material-UI (MUI) v6.4.7**
- **Purpose**: Component library for consistent, professional UI design
- **Components Used**: 
  - Container, Typography, Box, Grid, Paper - Layout and structure
  - Button, TextField, CircularProgress - Interactive elements
- **Styling**: Uses Emotion for CSS-in-JS styling (@emotion/react, @emotion/styled)

#### 3. **WebRTC with webrtc-adapter (v7.7.1)**
- **Purpose**: Real-time peer-to-peer audio/video communication
- **Usage**: 
  - Handles video/audio streams in meetings
  - Can replace video stream with 3D avatar stream
  - Cross-browser compatibility through adapter library

#### 4. **A-Frame**
- **Purpose**: Web framework for building 3D/VR experiences
- **Usage**: Renders 3D avatars in the meeting environment
- **Integration**: Works with Jeeliz FaceFilter for real-time avatar animation

#### 5. **Jeeliz FaceFilter**
- **Purpose**: Real-time face detection and tracking
- **Usage**: 
  - Detects facial features from webcam feed
  - Computes lip-sync coefficients for avatar animation
  - Enables switching between webcam and avatar modes
- **Location**: `/frontend/jeelizFaceFilterES6.js`

#### 6. **Axios (v1.8.3)**
- **Purpose**: HTTP client for API requests
- **Usage**: Communicates with Azure Functions backend for data processing

### Backend Technologies

#### 1. **Azure Functions (Python 3.11)**
- **Purpose**: Serverless compute for event-driven processing
- **Hosting**: All backend APIs are implemented as Azure Functions
- **Key Functions**:
  - `UploadAudio` - Handles audio file uploads
  - `UploadImage` - Handles image uploads for OCR
  - `ProcessTranscription` - Transcribes audio using Azure Speech
  - `AnalyzeText` - Extracts key phrases from text
  - `SummarizeTranscript` - Generates AI summaries
  - `ProcessMeeting` - Orchestrates meeting data processing
  - `StoreData` - Persists data to Cosmos DB

#### 2. **Azure Cognitive Services - Speech SDK**
- **Purpose**: Speech-to-text transcription
- **Package**: `azure-cognitiveservices-speech`
- **Usage**:
  - Converts audio input to text transcripts
  - Processes audio in real-time for lip-sync text generation
  - Used in both Azure Functions and WebSocket server
- **Configuration**: Requires SPEECH_API_KEY and SPEECH_REGION

#### 3. **Azure Cognitive Services - Computer Vision**
- **Purpose**: Image analysis and OCR
- **Package**: `azure-cognitiveservices-vision-computervision`
- **Usage**: Extracts text from whiteboard images and meeting screenshots

#### 4. **Azure AI Language (Text Analytics)**
- **Purpose**: Natural language processing
- **Package**: `azure-ai-textanalytics`
- **Features Used**:
  - Key phrase extraction
  - Sentiment analysis
  - Action item identification

#### 5. **Azure Cosmos DB**
- **Purpose**: NoSQL database for storing meeting data
- **Package**: `azure-cosmos`
- **Data Stored**:
  - Meeting transcripts
  - Key phrases
  - Summaries
  - Meeting metadata
- **Query Pattern**: Uses SQL API for data retrieval

#### 6. **Python WebSocket Server**
- **Purpose**: Real-time bidirectional communication
- **Package**: `websockets`
- **Usage**:
  - Receives audio data from client in real-time
  - Processes audio for lip-sync text generation
  - Returns lip-sync text to client for avatar animation
- **Location**: `/backend/websocket_server.py`

#### 7. **Supporting Python Libraries**
- **numpy**: Audio data processing and manipulation
- **wave**: WAV file handling for speech recognition
- **pydub**: Audio format conversion
- **asyncio**: Asynchronous WebSocket communication

---

## Architecture

### Data Flow

```
User Input (Audio/Image/Text)
    ↓
Frontend (React + WebRTC)
    ↓
Azure Functions (Python)
    ↓
┌─────────────────────────────────────┐
│  Azure Cognitive Services           │
│  - Speech Service (Transcription)   │
│  - Computer Vision (OCR)            │
│  - Text Analytics (Key Phrases)     │
└─────────────────────────────────────┘
    ↓
Azure OpenAI (Summarization) ← GenAI
    ↓
Azure Cosmos DB (Storage)
    ↓
Frontend Dashboard (Display Results)
```

### Real-time Avatar Flow

```
Webcam Feed → Jeeliz FaceFilter → Face Detection
    ↓
Audio Input → WebSocket → Azure Speech → Lip-sync Text
    ↓
A-Frame → 3D Avatar Rendering with Animation
    ↓
WebRTC Stream → Remote Participants
```

---

## Generative AI Integration

### 1. **Azure OpenAI Service**

**Primary Use Case**: Meeting Transcript Summarization

**Implementation Details**:
- **Location**: `/backend/meeting-functions/SummarizeTranscript/__init__.py`
- **Package**: `openai` (Azure OpenAI SDK)
- **Model**: GPT deployment (configurable via OPENAI_DEPLOYMENT_NAME)
- **API Version**: "2025-01-01-preview"

**How It Works**:
```python
# Initialize Azure OpenAI client
client = AzureOpenAI(
    azure_endpoint=os.environ["OPENAI_ENDPOINT"],
    api_key=os.environ["OPENAI_API_KEY"],
    api_version="2025-01-01-preview"
)

# Generate summary using chat completions
response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "system", "content": "You are a helpful assistant that summarizes meeting transcripts."},
        {"role": "user", "content": f"Summarize the following meeting transcript:\n\n{transcript}"}
    ]
)
```

**What GenAI Does**:
1. **Input**: Takes full meeting transcript from Cosmos DB
2. **Processing**: Uses GPT model to understand context, identify key points, and generate concise summary
3. **Output**: Returns a natural language summary of the meeting
4. **Benefits**: 
   - Saves time by condensing lengthy transcripts
   - Identifies main discussion points
   - Captures important decisions and outcomes
   - Maintains context and coherence

**Configuration Requirements**:
- `OPENAI_ENDPOINT`: Azure OpenAI service endpoint
- `OPENAI_API_KEY`: Authentication key
- `OPENAI_API_VERSION`: API version (currently "2025-01-01-preview")
- `OPENAI_DEPLOYMENT_NAME`: Specific GPT model deployment name

### 2. **Azure AI Language (Complementary to GenAI)**

While not strictly "generative," Azure AI Language provides intelligent text analysis:
- **Key Phrase Extraction**: Identifies important topics and concepts
- **Sentiment Analysis**: Understands emotional tone
- **Action Item Detection**: Finds tasks and follow-ups

This works in conjunction with Azure OpenAI to provide comprehensive meeting intelligence.

---

## Key Features

### 1. **Audio Transcription**
- Real-time audio-to-text conversion using Azure Speech Service
- Supports multiple audio formats through pydub
- Processes audio at 16 kHz sample rate for optimal quality

### 2. **Image OCR**
- Extracts text from whiteboard images
- Uses Azure Computer Vision for optical character recognition
- Useful for capturing visual information from meetings

### 3. **Text Analysis**
- Extracts key phrases from meeting transcripts
- Analyzes sentiment and tone
- Identifies action items and important points

### 4. **AI-Powered Summarization** (GenAI)
- Generates concise summaries of meeting transcripts
- Uses Azure OpenAI GPT models
- Maintains context and identifies key decisions

### 5. **3D Avatar Integration**
- Real-time face detection and tracking
- Lip-sync animation based on speech
- Toggle between webcam and avatar modes

### 6. **Data Persistence**
- All meeting data stored in Azure Cosmos DB
- Queryable for historical analysis
- Supports cross-partition queries

### 7. **Dashboard**
- User-friendly interface for uploading and processing data
- Real-time feedback on processing status
- Display of transcripts, summaries, and insights

---

## How Different Technologies Work Together

### Example Workflow: Processing a Meeting

1. **User Uploads Audio** (React + Axios)
   - User selects audio file in dashboard
   - Axios sends file to `/api/UploadAudio` endpoint

2. **Audio Transcription** (Azure Functions + Speech Service)
   - Azure Function receives audio file
   - Converts audio to WAV format using pydub
   - Azure Speech Service transcribes audio to text

3. **Text Analysis** (Azure AI Language)
   - Transcript sent to `/api/AnalyzeText`
   - Key phrases extracted
   - Sentiment analyzed

4. **Data Storage** (Cosmos DB)
   - Transcript and analysis results stored with meeting_id
   - Data persisted for future retrieval

5. **Summarization** (Azure OpenAI - **GenAI**)
   - User requests summary via `/api/SummarizeTranscript`
   - Function fetches transcript from Cosmos DB
   - Azure OpenAI GPT model generates summary
   - Summary returned to user

6. **Display Results** (React + Material-UI)
   - Dashboard displays transcript, key phrases, and summary
   - Clean, organized interface using MUI components

### Real-time Meeting Enhancement

1. **Webcam Capture** (Browser API)
   - User grants camera access
   - Video stream captured from webcam

2. **Face Detection** (Jeeliz FaceFilter)
   - Real-time face tracking
   - Computes facial feature positions

3. **Audio Processing** (WebSocket + Azure Speech)
   - Audio sent to WebSocket server
   - Azure Speech generates lip-sync text
   - Text sent back to client

4. **Avatar Rendering** (A-Frame)
   - 3D avatar rendered in scene
   - Lip movements synchronized with speech
   - Facial expressions mapped from detection

5. **WebRTC Streaming**
   - Avatar stream sent to remote participants
   - Peer-to-peer connection maintained

---

## Summary

**MeetingLens** is a sophisticated application that combines:
- **Modern Frontend**: React, Material-UI, WebRTC for responsive, real-time interfaces
- **Serverless Backend**: Azure Functions for scalable, event-driven processing
- **AI Services**: Azure Cognitive Services for speech, vision, and language processing
- **Generative AI**: Azure OpenAI for intelligent summarization using GPT models
- **3D Graphics**: A-Frame and Jeeliz for immersive avatar experiences
- **Cloud Storage**: Cosmos DB for reliable, scalable data persistence

The application demonstrates effective integration of multiple Azure services and modern web technologies to create an intelligent, user-friendly meeting assistant that leverages the power of **Generative AI** for summarization tasks.
