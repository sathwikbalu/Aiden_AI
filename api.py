import os
import shutil
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from graph import create_graph
import uuid
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

print("Starting server...", flush=True)

# Ensure uploads directory exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class AnalyzeResponse(BaseModel):
    summary: str
    action_items: list
    risks: list

@app.get("/")
async def health_check():
    return {"status": "ok", "message": "FastAPI is running"}

@app.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):
    try:
        # Generate a unique filename to avoid collisions
        file_extension = os.path.splitext(file.filename)[1].lower()
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = ""
        if file_extension == ".pdf":
            try:
                reader = PdfReader(file_path)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Error reading PDF: {str(e)}")
        else:
            # Read the file content for processing (assuming text for now based on main.py)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

        if not text.strip():
             raise HTTPException(status_code=400, detail="Could not extract text from file.")

        # Initialize Graph
        graph = create_graph()
        initial_state = {"document_text": text}
        
        # Run Agents
        result = graph.invoke(initial_state)
        
        # Extract results
        summary = result.get("summary", "No summary generated.")
        
        # Helper to serialize Pydantic objects if they are returned by agents
        def serialize_item(item, attr_name):
            if hasattr(item, attr_name):
                return getattr(item, attr_name)
            return str(item)

        action_items = []
        raw_actions = result.get("action_items", [])
        for action in raw_actions:
            action_items.append({
                "task": serialize_item(action, 'task'),
                "owner": serialize_item(action, 'owner'),
                "dependency": serialize_item(action, 'dependency')
            })

        risks = []
        raw_risks = result.get("risks", [])
        for risk in raw_risks:
            risks.append({
                "risk": serialize_item(risk, 'risk'),
                "impact": serialize_item(risk, 'impact')
            })

        return {
            "summary": summary,
            "action_items": action_items,
            "risks": risks
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Optional: Cleanup uploaded file after processing if not needed storage
        # os.remove(file_path)
        pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
