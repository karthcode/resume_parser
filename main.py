from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import os, json, requests
from parser.llm_parser import extract_resume_fields_with_llm
from parser.ocr import extract_text_from_pdf

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Serve frontend
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    return FileResponse("frontend/index.html")

@app.post("/parse-resume/")
async def parse_resume(file: UploadFile = File(...)):
    path = os.path.join(UPLOAD_DIR, file.filename)
    with open(path, "wb") as f:
        f.write(await file.read())

    resume_text = extract_text_from_pdf(path)
    parsed = extract_resume_fields_with_llm(resume_text)

    # Try to extract pure JSON from messy LLM output
    try:
        json_start = parsed.find("{")
        json_end = parsed.rfind("}") + 1
        clean_json = parsed[json_start:json_end]
        parsed_dict = json.loads(clean_json)
    except:
        parsed_dict = {"error": "Could not parse JSON from LLM output"}
        return {"parsed_resume": parsed_dict}

    # Send parsed data to Express backend for MongoDB storage
    try:
        save_response = requests.post(
            "http://localhost:5000/upload-resume",
            json={"parsed_resume": parsed_dict},
            headers={"Content-Type": "application/json"}
        )

        if save_response.status_code != 200:
            return {
                "error": "Parsed successfully, but failed to store in DB",
                "db_response": save_response.text,
                "parsed_resume": parsed_dict
            }

    except Exception as e:
        return {
            "error": f"Parsed successfully, but error posting to DB: {str(e)}",
            "parsed_resume": parsed_dict
        }

    return {"parsed_resume": parsed_dict}
