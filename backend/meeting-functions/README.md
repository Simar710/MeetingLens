# MeetingLens - Backend

## Overview

The backend of MeetingLens provides APIs for handling audio, image, and text data, as well as managing meeting-related operations. It is implemented using Azure Functions and supports RESTful endpoints.

---

## Features

1. **Audio Upload and Processing**:
   - Upload audio files for processing and transcription.

2. **Image Upload**:
   - Upload images for analysis or storage.

3. **Text Analysis**:
   - Analyze transcripts for key phrases or other insights.

4. **Meeting Management**:
   - Store meeting data, process meetings, and summarize transcripts.

---

## API Endpoints and Testing

### 1. **Upload Audio**
- **Endpoint**: `/api/UploadAudio`
- **Method**: `POST`
- **Description**: Upload an audio file for processing.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/UploadAudio' \
  --form 'audio=@"/path/to/audio.wav"'
  ```

### 2. **Upload Image**
- **Endpoint**: `/api/UploadImage`
- **Method**: `POST`
- **Description**: Upload an image for analysis or storage.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/UploadImage' \
  --form 'image=@"/path/to/image.jpg"'
  ```

### 3. **Analyze Text**
- **Endpoint**: `/api/AnalyzeText`
- **Method**: `POST`
- **Description**: Analyze a transcript for key phrases or other insights.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/AnalyzeText' \
  --header 'Content-Type: application/json' \
  --data '{"transcript": "Your transcript text here"}'
  ```

### 4. **Store Data**
- **Endpoint**: `/api/StoreData`
- **Method**: `POST`
- **Description**: Store meeting data, including the transcript and key phrases.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/StoreData' \
  --header 'Content-Type: application/json' \
  --data '{"meeting_id": "1", "transcript": "Your transcribed text here", "key_phrases": ["key phrase 1", "key phrase 2"]}'
  ```

### 5. **Process Meeting**
- **Endpoint**: `/api/ProcessMeeting`
- **Method**: `POST`
- **Description**: Process a meeting by uploading its audio and associating it with a meeting ID.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/ProcessMeeting' \
  --form 'meeting_id="121"' \
  --form 'audio=@"/path/to/audio.wav"'
  ```

### 6. **Summarize Transcript**
- **Endpoint**: `/api/SummarizeTranscript`
- **Method**: `POST`
- **Description**: Summarize the transcript of a meeting.
- **Testing with `curl`**:
  ```bash
  curl --location 'http://localhost:7071/api/SummarizeTranscript' \
  --header 'Content-Type: application/json' \
  --data '{"meeting_id":121}'
  ```

---

## How to Run the Backend

### Prerequisites
1. Install Azure Functions Core Tools:
   ```bash
   npm install -g azure-functions-core-tools@4 --unsafe-perm true
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Steps to Run
1. Navigate to the backend directory:
   ```bash
   cd /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend/meeting-functions
   ```
2. Add your Azure Speech API credentials to `local.settings.json`:
   ```json
   {
       "Values": {
           "SPEECH_API_KEY": "your_speech_api_key",
           "SPEECH_REGION": "your_speech_region"
       }
   }
   ```
3. Start the Azure Functions backend:
   ```bash
   func start
   ```

---

## Next Steps

1. **Add More APIs**:
   - Extend functionality for additional meeting-related operations.

2. **Optimize Performance**:
   - Test and debug the backend for scalability and performance.

3. **Documentation**:
   - Add detailed API documentation for developers.

---

## License
This project is licensed under the Apache License 2.0. See the `LICENSE` file for details.