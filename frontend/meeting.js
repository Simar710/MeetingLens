import { initFaceFilter } from './jeelizFaceFilterES6.js'; // Correct relative path
import 'webrtc-adapter'; // Ensure WebRTC adapter is loaded

let isAvatarMode = false;
let avatarCanvas = null;
let webcamStream = null;

document.addEventListener('DOMContentLoaded', () => {
    const toggleAvatarButton = document.getElementById('toggle-avatar-mode');
    avatarCanvas = document.getElementById('avatar-canvas');

    if (!toggleAvatarButton || !avatarCanvas) {
        console.error('Required DOM elements not found.');
        return;
    }

    // Initialize FaceFilter for real-time face detection
    initFaceFilter(avatarCanvas, (coefficients) => {
        console.log('Face coefficients:', coefficients);
        // TODO: Map coefficients to avatar animations
    });

    // Toggle between avatar mode and webcam mode
    toggleAvatarButton.addEventListener('click', () => {
        isAvatarMode = !isAvatarMode;

        if (isAvatarMode) {
            avatarCanvas.style.display = 'block';
            navigator.mediaDevices.getUserMedia({ video: true }).then((stream) => {
                webcamStream = stream;
                console.log('Webcam stream accessed for avatar mode.');
                // TODO: Replace video stream with avatar stream in WebRTC
            }).catch((error) => {
                console.error('Error accessing webcam:', error);
            });
        } else {
            avatarCanvas.style.display = 'none';
            if (webcamStream) {
                webcamStream.getTracks().forEach((track) => track.stop());
                webcamStream = null;
            }
            console.log('Switched to webcam mode.');
        }
    });
});
