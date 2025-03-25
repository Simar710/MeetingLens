import logging
import azure.functions as func
import os
import openai
from openai import AzureOpenAI 
from azure.cosmos import CosmosClient, exceptions

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("SummarizeTranscript function triggered.")
    
    # Load environment variables
    openai.api_key = "2025-01-01-preview"
    openai.api_base = os.getenv("OPENAI_ENDPOINT")  # Azure OpenAI endpoint
    openai.api_version = os.getenv("OPENAI_API_VERSION")  # API version
    deployment_name = os.getenv("OPENAI_DEPLOYMENT_NAME")  # Deployment name
    cosmos_db_url = os.getenv("COSMOS_DB_URL")  # Cosmos DB URL
    cosmos_db_key = os.getenv("COSMOS_DB_KEY")  # Cosmos DB Key
    cosmos_db_name = os.getenv("COSMOS_DB_NAME")  # Cosmos DB Name
    cosmos_container_name = os.getenv("COSMOS_CONTAINER_NAME")  # Cosmos DB Container Name
    
    client = AzureOpenAI(
        azure_endpoint=os.environ["OPENAI_ENDPOINT"],
        api_key=os.environ["OPENAI_API_KEY"],
        api_version="2025-01-01-preview"
    )

    # Validate environment variables
    if not all([openai.api_key, openai.api_base, openai.api_version, deployment_name, cosmos_db_url, cosmos_db_key, cosmos_db_name, cosmos_container_name]):
        logging.error("One or more environment variables are missing.")
        return func.HttpResponse("Environment variables are not properly configured.", status_code=500)

    # Get the meeting_id from the request
    try:
        meeting_id = req.params.get('meeting_id')
        if not meeting_id:
            req_body = req.get_json()
            meeting_id = req_body.get('meeting_id')
        if not meeting_id:
            logging.error("No meeting_id provided in the request.")
            return func.HttpResponse("No meeting_id provided.", status_code=400)
    except Exception as e:
        logging.error(f"Error retrieving meeting_id: {str(e)}")
        return func.HttpResponse(f"Error retrieving meeting_id: {str(e)}", status_code=400)

    # Fetch the transcript from Cosmos DB
    try:
        cosmos_client = CosmosClient(cosmos_db_url, credential=cosmos_db_key)
        database = cosmos_client.get_database_client(cosmos_db_name)
        container = database.get_container_client(cosmos_container_name)

        # Query the transcript for the given meeting_id
        query = f"SELECT c.transcript FROM c WHERE c.id = '{meeting_id}'"
        items = list(container.query_items(query=query, enable_cross_partition_query=True))
        if not items:
            logging.error(f"No transcript found for meeting_id: {meeting_id}")
            return func.HttpResponse(f"No transcript found for meeting_id: {meeting_id}", status_code=404)
        transcript = items[0]['transcript']
        logging.info(f"Transcript fetched for meeting_id {meeting_id}: {transcript}")
    except exceptions.CosmosHttpResponseError as e:
        logging.error(f"Error fetching transcript from Cosmos DB: {str(e)}")
        return func.HttpResponse(f"Error fetching transcript from Cosmos DB: {str(e)}", status_code=500)

    # Use Azure OpenAI for transcript summarization
    try:
        response = client.chat.completions.create(
            model=deployment_name,  # Use the correct deployment name
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes meeting transcripts."},
                {"role": "user", "content": f"Summarize the following meeting transcript:\n\n{transcript}"}
            ]
        )
        summary = response.choices[0].message.content.strip()
        logging.info(f"Summary generated: {summary}")
        return func.HttpResponse(summary, status_code=200)
    except Exception as e:
        logging.error(f"Error summarizing transcript: {str(e)}")
        return func.HttpResponse(f"Error summarizing transcript: {str(e)}", status_code=500)