# MeetingLens - Meeting Dashboard

## Overview

The `meeting-dashboard` directory contains the frontend code for the MeetingLens dashboard. This dashboard provides an interface for users to manage and join meetings, toggle between webcam and avatar modes, and interact with the 3D avatar environment.

---

## Features

1. **Meeting Management**:
   - Create, join, and manage virtual meetings (yet to implement).
   - View participant lists and meeting details (yet to implement).
   - Upload Audio, Transcribe audio, Summarize Transcription, Analyze text to gather keywords, process meeting and store everything in CosmosDB.

2. **Avatar Mode**:
   - Toggle between webcam and avatar modes.
   - Real-time lip-syncing and facial expressions for avatars.

3. **WebRTC Integration**:
   - Peer-to-peer video/audio communication using WebRTC.

4. **Responsive Design**:
   - Optimized for both desktop and mobile devices.

---

## Directory Structure

- **`/public`**: Contains static assets such as images, fonts, and the HTML template.
- **`/src`**: Contains the React components, styles, and utility functions for the dashboard.
  - **`/components`**: Reusable React components for the UI.
  - **`/pages`**: Page-level components for routing.
  - **`/services`**: API service functions for backend communication.
  - **`/styles`**: CSS and styling files.

---

## Setup Instructions

### Prerequisites
1. **Node.js**: Ensure Node.js is installed on your system.
2. **npm or yarn**: A package manager for installing dependencies.

### Steps to Run
1. Navigate to the `meeting-dashboard` directory:
   ```bash
   cd /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/meeting-dashboard
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm start
   ```
4. Open the application in your browser at:
   ```
   http://localhost:3000
   ```

---

## Usage

1. **Create a Meeting**:
   - Click on the "Create Meeting" button.
   - Enter meeting details and share the meeting link with participants.

2. **Join a Meeting**:
   - Enter the meeting ID or link in the "Join Meeting" section.
   - Toggle between webcam and avatar modes during the meeting.

3. **Avatar Mode**:
   - Switch to avatar mode to use a 3D avatar with real-time lip-syncing.
   - Customize the avatar's appearance and expressions.

---

## Next Steps

1. **Enhance UI/UX**:
   - Add more customization options for avatars.
   - Improve the responsiveness of the dashboard.

2. **Integrate Backend APIs**:
   - Connect the dashboard with backend APIs for meeting management and real-time communication.

3. **Testing**:
   - Perform end-to-end testing to ensure smooth functionality.