import os
import azure.cognitiveservices.speech as speechsdk

# Load Azure Speech Service credentials from environment variables
speech_key = os.getenv("SPEECH_API_KEY")
service_region = os.getenv("SPEECH_REGION")

if not speech_key or not service_region:
    raise ValueError("SPEECH_API_KEY or SPEECH_REGION environment variable is not set.")

# Configure the speech recognizer
speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config)

print("Speak into your microphone...")
result = speech_recognizer.recognize_once()

if result.reason == speechsdk.ResultReason.RecognizedSpeech:
    print("Recognized: {}".format(result.text))
elif result.reason == speechsdk.ResultReason.NoMatch:
    print("No speech recognized: {}".format(result.no_match_details))
elif result.reason == speechsdk.ResultReason.Canceled:
    print("Speech Recognition canceled: {}".format(result.cancellation_details.reason))