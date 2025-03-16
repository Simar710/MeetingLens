import logging
import azure.functions as func
import os
import requests
import json

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("ProcessMeeting function triggered.")

    # Get the meeting ID and audio file from the request
    try:
        meeting_id = req.form.get('meeting_id')
        audio_file = req.files.get('audio')
    except Exception as e:
        return func.HttpResponse(f"Error parsing request: {str(e)}", status_code=400)

    if not meeting_id or not audio_file:
        return func.HttpResponse("Missing meeting_id or audio file.", status_code=400)

    # Step 1: Upload audio and get transcription
    upload_audio_url = os.getenv("UPLOAD_AUDIO_URL")
    if not upload_audio_url:
        return func.HttpResponse("UPLOAD_AUDIO_URL environment variable is not set.", status_code=500)

    audio_response = requests.post(upload_audio_url, files={'audio': (audio_file.filename, audio_file.stream, audio_file.content_type)})
    logging.info(f"Audio transcription response: {audio_response.text}")
    if audio_response.status_code != 200:
        return func.HttpResponse(f"Error in audio transcription: {audio_response.text}", status_code=500)

    transcript = audio_response.text

    # Step 2: Analyze the transcript
    analyze_text_url = os.getenv("ANALYZE_TEXT_URL")
    if not analyze_text_url:
        return func.HttpResponse("ANALYZE_TEXT_URL environment variable is not set.", status_code=500)

    analyze_response = requests.post(analyze_text_url, json={'transcript': transcript})
    logging.info(f"Text analysis response: {analyze_response.text}")
    if analyze_response.status_code != 200:
        return func.HttpResponse(f"Error in text analysis: {analyze_response.text}", status_code=500)

    try:
        key_phrases = analyze_response.json().get('key_phrases')
    except ValueError as e:
        return func.HttpResponse(f"Error decoding JSON response from text analysis: {str(e)}", status_code=500)

    # Step 3: Store the data in Azure Cosmos DB
    store_data_url = os.getenv("STORE_DATA_URL")
    if not store_data_url:
        return func.HttpResponse("STORE_DATA_URL environment variable is not set.", status_code=500)

    store_response = requests.post(store_data_url, json={
        'meeting_id': meeting_id,
        'transcript': transcript,
        'key_phrases': key_phrases
    })
    if store_response.status_code != 200:
        return func.HttpResponse(f"Error in storing data: {store_response.text}", status_code=500)

    return func.HttpResponse("Meeting processed successfully.")