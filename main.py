from fastapi import FastAPI, UploadFile, File, Form
import shutil
from fastapi.middleware.cors import CORSMiddleware
from models.gemini import analyze_resume
from utils.pdf_reader import extract_text

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Allow only PDFs
    if file.content_type != "application/pdf":
        return {
            "success": False,
            "error": "Only PDF files are allowed."
        }

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text(file_path)

    if not resume_text.strip():
        return {
            "success": False,
            "error": "No readable text found in the uploaded PDF."
        }

    analysis = analyze_resume(
        resume_text,
        job_description
    )

    return {
        "success": True,
        "filename": file.filename,
        "analysis": analysis
    }