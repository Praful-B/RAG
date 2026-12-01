from fastapi import FastAPI, UploadFile, File
from rag.config import UPLOAD

import os

app = FastAPI()

os.makedirs(UPLOAD, exist_ok=True)
@app.get("/")
async def root():
    return {"message" : "hello world"}

@app.post("/upload")
async def upload_file(file : UploadFile = File(...)):
    """
        TODO :  dont save file names cause can be used to escape upload folder and change stuff (../../---)
                    use UUID instead
                
    """
    content = await file.read()
    file_path = os.path.join(UPLOAD, os.path.basename(file.filename))
    
    with open(file_path, "wb") as f:
        f.write(content)
        
    return {
        "filename" : file.filename,
        "content_type" : file.content_type,
        "size" : len(content),
        "saved_to" : file_path
    }