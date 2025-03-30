import asyncio
import websockets
import json
import os
import azure.cognitiveservices.speech as speechsdk
import logging
import wave
import tempfile
import numpy as np

connected_clients = set()

# Load environment variables from local.settings.json
def load_local_settings():
    settings_file = "/Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend/meeting-functions/local.settings.json"
    try:
        with open(settings_file, "r") as f:
            settings = json.load(f)
            for key, value in settings.get("Values", {}).items():
                os.environ[key] = value
        logging.info("Environment variables loaded from local.settings.json")
    except Exception as e:
        logging.error(f"Error loading local.settings.json: {e}")

def save_audio_data_to_wav(audio_data):
    # Save the list of audio data to a temporary WAV file
    try:
        audio_array = np.array(audio_data, dtype=np.int16)  # Convert to 16-bit PCM format
        temp_wav_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        with wave.open(temp_wav_file.name, "wb") as wav_file:
            wav_file.setnchannels(1)  # Mono audio
            wav_file.setsampwidth(2)  # 16-bit samples
            wav_file.setframerate(16000)  # 16 kHz sample rate
            wav_file.writeframes(audio_array.tobytes())
        return temp_wav_file.name
    except Exception as e:
        logging.error(f"Error saving audio data to WAV: {e}")
        return None

def process_audio_for_lip_sync(audio_data):
    # Use Azure Speech SDK to convert audio to text
    speech_key = os.getenv("SPEECH_API_KEY")
    service_region = os.getenv("SPEECH_REGION")
    if not speech_key or not service_region:
        logging.error("SPEECH_API_KEY or SPEECH_REGION is not set.")
        return ""
    
    wav_file_path = save_audio_data_to_wav(audio_data)
    if not wav_file_path:
        return ""

    try:
        speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
        audio_config = speechsdk.AudioConfig(filename=wav_file_path)
        recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
        result = recognizer.recognize_once()
        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            return result.text
        return ""
    finally:
        if wav_file_path and os.path.exists(wav_file_path):
            os.remove(wav_file_path)

async def handle_client(websocket):
    logging.info("New WebSocket connection established.")
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            logging.info(f"Received message: {message}")
            data = json.loads(message)
            if "audio" in data:
                audio_data = data["audio"]
                text = process_audio_for_lip_sync(audio_data)
                response = json.dumps({"lip_sync_text": text})
                logging.info(f"Sending response: {response}")
                await websocket.send(response)
    except Exception as e:
        logging.error(f"WebSocket error: {e}")
    finally:
        connected_clients.remove(websocket)
        logging.info("WebSocket connection closed.")

async def main():
    logging.info("Starting WebSocket server on ws://localhost:8765")
    async with websockets.serve(handle_client, "localhost", 8765):
        await asyncio.Future()  # Run forever

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    load_local_settings()
    asyncio.run(main())
