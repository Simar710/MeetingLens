# MeetingLens

## Overview

MeetingLens is a web-based application designed to enhance virtual meetings by integrating 3D avatars and real-time lip-syncing. The project leverages WebRTC for video/audio communication, Azure Speech SDK for audio-to-text conversion, and Jeeliz FaceFilter for real-time face detection and avatar animation.

---

## Features

1. **3D Avatar Integration**:
   - A-Frame is used for rendering 3D avatars in the meeting environment.
   - Jeeliz FaceFilter is integrated for real-time face detection and lip-sync coefficient computation.
   - Users can toggle between webcam mode and avatar mode.

2. **Real-Time Lip-Syncing**:
   - Audio data is processed using Azure Speech SDK to generate lip-sync text.
   - The text is used to animate the avatar's lips in real time.

3. **WebRTC Integration**:
   - WebRTC Adapter is used for peer-to-peer video/audio communication.
   - The video stream can be replaced with the avatar stream during avatar mode.

4. **WebSocket Server**:
   - A WebSocket server is implemented to handle real-time communication between the client and the backend.
   - Audio data is sent to the backend for processing, and lip-sync text is returned to the client.

---

## Project Structure

### Backend
- **File**: `/Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend/websocket_server.py`
  - Implements a WebSocket server to process audio data and generate lip-sync text using Azure Speech SDK.
  - Handles audio data in WAV format and performs speech recognition.

### Frontend
- **File**: `/Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/frontend/meeting.js`
  - Manages the toggle functionality between webcam mode and avatar mode.
  - Initializes Jeeliz FaceFilter for real-time face detection.
  - Integrates WebRTC for video/audio communication.

- **File**: `/Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/frontend/meeting.html`
  - Provides the user interface for toggling between webcam and avatar modes.
  - Includes a 3D scene rendered using A-Frame.

- **File**: `/Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/frontend/jeelizFaceFilterES6.js`
  - Implements the initialization of Jeeliz FaceFilter for face detection and lip-sync coefficient computation.

---

## Setup Instructions

### Prerequisites
1. **Node.js**: Ensure Node.js is installed for managing frontend dependencies.
2. **Python**: Install Python 3.x for running the backend server.
3. **Azure Speech SDK**: Set up an Azure Speech resource and obtain the `SPEECH_API_KEY` and `SPEECH_REGION`.
4. **WebRTC Adapter**: Ensure the `webrtc-adapter` library is installed in the frontend.

---

## Steps to Run the Project

### 1. **Backend Setup**

#### Using Azure Functions (`func start`)
1. Navigate to the backend directory:
   ```bash
   cd /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend/meeting-functions
   ```
2. Install Azure Functions Core Tools if not already installed:
   ```bash
   npm install -g azure-functions-core-tools@4 --unsafe-perm true
   ```
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add your Azure Speech API credentials to `local.settings.json`:
   ```json
   {
       "Values": {
           "SPEECH_API_KEY": "your_speech_api_key",
           "SPEECH_REGION": "your_speech_region"
       }
   }
   ```
5. Start the Azure Functions backend:
   ```bash
   func start
   ```

#### Using Python WebSocket Server
1. Navigate to the backend directory:
   ```bash
   cd /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend
   ```
2. Install required Python packages:
   ```bash
   pip install websockets azure-cognitiveservices-speech numpy
   ```
3. Start the WebSocket server:
   ```bash
   python websocket_server.py
   ```

---

### 2. **Frontend Setup**

#### Running the React Frontend
1. Navigate to the frontend directory:
   ```bash
   cd /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the React development server:
   ```bash
   npm start
   ```
4. Open the application in your browser at:
   ```
   http://localhost:3000
   ```

---

## How to Use
1. Open the application in a browser.
2. Click the "Toggle Avatar Mode" button to switch between webcam and avatar modes.
3. In avatar mode:
   - The avatar will animate based on real-time face detection.
   - Lip-syncing will be performed using audio input.

---

## Key Changes Made

### Backend
- Implemented a WebSocket server in `websocket_server.py` to process audio data and generate lip-sync text using Azure Speech SDK.
- Added functionality to save audio data as WAV files and perform speech recognition.

### Frontend
- Created `meeting.js` to manage avatar mode, initialize Jeeliz FaceFilter, and integrate WebRTC.
- Updated `meeting.html` to include a 3D avatar rendered using A-Frame.
- Added `jeelizFaceFilterES6.js` to initialize and manage Jeeliz FaceFilter for real-time face detection.

---

## Next Steps
1. **Enhance Avatar Animations**:
   - Map face coefficients to avatar animations for more realistic expressions.
2. **Integrate WebRTC Signaling**:
   - Implement room creation and joining functionality for multi-user meetings.
3. **Optimize Performance**:
   - Test and debug the application for smooth performance across devices.

---

## Acknowledgments
- **Jeeliz FaceFilter**: For real-time face detection and lip-sync computation.
- **Azure Speech SDK**: For audio-to-text conversion.
- **A-Frame**: For rendering 3D avatars.

---
