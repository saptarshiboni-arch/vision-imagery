import base64
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from brain_of_the_doctor import analyze_image_with_query 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def handle_analysis(file: UploadFile = File(...)):
    # 1. Read the uploaded file and encode it to Base64
    image_bytes = await file.read()
    encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    # 2. Call your logic with the required arguments
    # We pass a default query since the UI is currently just an image upload
    ai_response = analyze_image_with_query(
        query="Analyze this medical image and provide a diagnosis.",
        model="llama-3.2-90b-vision-preview",
        encoded_image=encoded_image
    )

    # 3. Return the results in a format the HTML can read
    return {
        "diagnosis": ai_response,
        "treatment": "Follow-up required based on AI results.",
        "prescription": "Consult a pharmacist for recommended OTC meds."
    }