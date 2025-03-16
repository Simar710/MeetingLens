import logging
import azure.functions as func
import os

import json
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

    # Get the transcript from the request
    transcript = req.get_json().get('transcript')
    if not transcript:
        return func.HttpResponse("No transcript provided.", status_code=400)

    # Initialize the Text Analytics Client
    text_analytics_client = TextAnalyticsClient(endpoint=language_endpoint, credential=AzureKeyCredential(language_key))

    # Analyze the transcript
    response = text_analytics_client.extract_key_phrases(documents=[transcript])
    key_phrases = response[0].key_phrases if response else []

    return func.HttpResponse(
        body=json.dumps({"key_phrases": key_phrases}),
        mimetype="application/json",
        status_code=200
    )
