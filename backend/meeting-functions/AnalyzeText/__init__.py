import logging
import azure.functions as func
import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("AnalyzeText function triggered.")

    # Load Azure AI Language credentials from environment variables
    language_key = os.getenv("LANGUAGE_API_KEY")
    language_endpoint = os.getenv("LANGUAGE_ENDPOINT")

    if not language_key or not language_endpoint:
        return func.HttpResponse(
            "LANGUAGE_API_KEY or LANGUAGE_ENDPOINT environment variable is not set.",
            status_code=500
        )

    # Get the transcribed text from the request body
    try:
        req_body = req.get_json()
    except ValueError:
        return func.HttpResponse("Invalid JSON", status_code=400)

    transcript = req_body.get('transcript')
    if not transcript:
        return func.HttpResponse("No transcript provided.", status_code=400)

    # Analyze the transcript using Azure AI Language
    client = TextAnalyticsClient(endpoint=language_endpoint, credential=AzureKeyCredential(language_key))
    response = client.extract_key_phrases(documents=[transcript])
    key_phrases = response[0].key_phrases if response else []

    return func.HttpResponse(f"Extracted Key Phrases: {', '.join(key_phrases)}")