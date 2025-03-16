import logging
import azure.functions as func
import os
from azure.cosmos import CosmosClient, PartitionKey
import json

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("StoreData function triggered.")

    # Load Azure Cosmos DB credentials from environment variables
    cosmos_db_connection = os.getenv("COSMOS_DB_CONNECTION")
    if not cosmos_db_connection:
        return func.HttpResponse(
            "COSMOS_DB_CONNECTION environment variable is not set.",
            status_code=500
        )

    # Get the data from the request body
    try:
        req_body = req.get_json()
    except ValueError:
        return func.HttpResponse("Invalid JSON", status_code=400)

    meeting_id = req_body.get('meeting_id')
    transcript = req_body.get('transcript')
    key_phrases = req_body.get('key_phrases')

    if not meeting_id or not transcript or not key_phrases:
        return func.HttpResponse("Missing required fields.", status_code=400)

    # Store the data in Azure Cosmos DB
    client = CosmosClient.from_connection_string(cosmos_db_connection)
    database_name = 'MeetingDB'
    container_name = 'Transcripts'

    database = client.create_database_if_not_exists(id=database_name)
    container = database.create_container_if_not_exists(
        id=container_name,
        partition_key=PartitionKey(path="/meeting_id"),
        offer_throughput=400
    )

    item = {
        "id": meeting_id,
        "transcript": transcript,
        "key_phrases": key_phrases
    }
    container.upsert_item(item)

    return func.HttpResponse("Data stored successfully.")