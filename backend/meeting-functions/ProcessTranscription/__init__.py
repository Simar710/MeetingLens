# filepath: /Users/simardeepsingh/Desktop/Job_Projects/MeetingLens/backend/meeting-functions/ProcessTranscription/__init__.py
import logging
import azure.functions as func
import os
import azure.cognitiveservices.speech as speechsdk

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("ProcessTranscription function triggered.")

    # Load Azure Speech Service credentials from environment variables
    speech_key = os.getenv("SPEECH_API_KEY")
    service_region = os.getenv("SPEECH_REGION")

    if not speech_key or not service_region:
        return func.HttpResponse(
            "SPEECH_API_KEY or SPEECH_REGION environment variable is not set.",
            status_code=500
        )

    # Configure the speech recognizer
    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
    speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config)

    # Recognize speech
    result = speech_recognizer.recognize_once()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        return func.HttpResponse(f"Recognized: {result.text}")
    elif result.reason == speechsdk.ResultReason.NoMatch:
        speech_config.set_property(speechsdk.PropertyId.Speech_LogFilename, "speech_log.txt")
        return func.HttpResponse(f"No speech recognized: {result.no_match_details}")
    elif result.reason == speechsdk.ResultReason.Canceled:
        speech_config.set_property(speechsdk.PropertyId.Speech_LogFilename, "speech_log.txt")
        return func.HttpResponse(f"Speech Recognition canceled: {result.cancellation_details.reason}")

    return func.HttpResponse("Speech recognition completed.")