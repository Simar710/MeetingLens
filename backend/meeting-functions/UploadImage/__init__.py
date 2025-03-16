import logging
import azure.functions as func
import os
from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from msrest.authentication import CognitiveServicesCredentials
import tempfile

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("UploadImage function triggered.")

    # Load Azure Cognitive Services credentials from environment variables
    vision_key = os.getenv("VISION_API_KEY")
    vision_endpoint = os.getenv("VISION_ENDPOINT")

    if not vision_key or not vision_endpoint:
        return func.HttpResponse(
            "VISION_API_KEY or VISION_ENDPOINT environment variable is not set.",
            status_code=500
        )

    # Get the uploaded image file
    image_file = req.files.get('image')
    if not image_file:
        return func.HttpResponse(
            "No image file uploaded.",
            status_code=400
        )

    # Save the uploaded image file to a temporary location
    temp_image_file = tempfile.NamedTemporaryFile(delete=False)
    image_file.save(temp_image_file.name)

    # Perform OCR using Azure Cognitive Services
    client = ComputerVisionClient(vision_endpoint, CognitiveServicesCredentials(vision_key))
    with open(temp_image_file.name, "rb") as image_stream:
        ocr_result = client.recognize_printed_text_in_stream(image_stream)

    # Clean up the temporary file
    os.remove(temp_image_file.name)

    # Extract text from OCR result
    extracted_text = ""
    for region in ocr_result.regions:
        for line in region.lines:
            for word in line.words:
                extracted_text += word.text + " "
            extracted_text += "\n"

    return func.HttpResponse(f"Extracted Text: {extracted_text}")