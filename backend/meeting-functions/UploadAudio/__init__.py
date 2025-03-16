import logging
import azure.functions as func
import os
import azure.cognitiveservices.speech as speechsdk
import tempfile

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("UploadAudio function triggered.")

    # Load Azure Speech Service credentials from environment variables
    speech_key = os.getenv("SPEECH_API_KEY")
    service_region = os.getenv("SPEECH_REGION")

    if not speech_key or not service_region:
        return func.HttpResponse(
            "SPEECH_API_KEY or SPEECH_REGION environment variable is not set.",
            status_code=500
        )

    # Get the uploaded audio file
    audio_file = req.files.get('audio')
    if not audio_file:
        return func.HttpResponse(
            "No audio file uploaded.",
            status_code=400
        )

    # Save the uploaded audio file to a temporary location
    temp_audio_file = tempfile.NamedTemporaryFile(delete=False)
    audio_file.save(temp_audio_file.name)

    # Configure the speech recognizer
    audio_input = speechsdk.AudioConfig(filename=temp_audio_file.name)
    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
    speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_input)

    # Recognize speech
    result = speech_recognizer.recognize_once()

    # Clean up the temporary file
    os.remove(temp_audio_file.name)

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        return func.HttpResponse(f"Recognized: {result.text}")
    elif result.reason == speechsdk.ResultReason.NoMatch:
        return func.HttpResponse(f"No speech recognized: {result.no_match_details}")
    elif result.reason == speechsdk.ResultReason.Canceled:
        return func.HttpResponse(f"Speech Recognition canceled: {result.cancellation_details.reason}")

    return func.HttpResponse("Speech recognition completed.")