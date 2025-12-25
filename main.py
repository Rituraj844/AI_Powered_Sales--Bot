from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from predictor import predict_sales
import shutil
import uvicorn
import os

app = FastAPI(title="AI-Powered Sales Predictor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    temp_file = f"temp_{file.filename}"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    predictions = predict_sales(temp_file)

    os.remove(temp_file)

    return {
        "status": "success",
        "predictions": predictions
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)