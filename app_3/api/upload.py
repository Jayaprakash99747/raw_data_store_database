# app_3/api/upload.py

import os
from fastapi import APIRouter, UploadFile, File
from uuid import uuid4

from app_3.ingestion.dispatcher import dispatch_file

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    ext = file.filename.split(".")[-1]
    unique_name = f"{uuid4()}.{ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    table_name = os.path.splitext(unique_name)[0]

    result = dispatch_file(file_path, table_name)

    return {"status": "success", "details": result}
