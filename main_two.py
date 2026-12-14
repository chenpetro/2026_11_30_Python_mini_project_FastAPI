from fastapi import FastAPI, File, HTTPException, UploadFile, Form
import os
import shutil
import pathlib

app = FastAPI()
appload_path = "y_files"
os.makedirs(appload_path, exist_ok=True)  # Create the directory if it doesn't exist

@app.post("/get_photo_name")

# def get_photo_name(file: UploadFile = File(...), description: str = Form(...)):
#     safe_filename = os.path.basename(file.filename)  # Sanitize the filename to prevent directory traversal

#     # Save the uploaded file to a temporary location
#     temp_file_path = os.path.join(appload_path, safe_filename)
#     with open(temp_file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     # Get the original filename and description
#     original_filename = file.filename

#     return {"filename": original_filename, "description": description, "file_path": temp_file_path}



@app.post("/photo")

def upload_photo(file: UploadFile = File(...)):
    safe_filename = os.path.basename(file.filename)  # Sanitize the filename to prevent directory
    file_path = os.path.join(appload_path, safe_filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        return {"error": f"{e}"}

    return {"message": f"File saved: {file_path}"}

@app.post("/forma") #save given file under given name. Extension is taken from the file itself. Name is given by user
def accept_form(
    name: str = Form( ... , min_length=5, max_length=25),
    age: int = Form( ... , gt=0, le=150),
    file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Uploaded file must have a filename")
    if pathlib.Path(name).name != name:
        raise HTTPException(status_code=400, detail="Name must not contain path separators")

    file_ext = pathlib.Path(file.filename).suffix.lower()
    file_ext = file_ext.strip()
    file_path = os.path.join(appload_path, f"{name}{file_ext}")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": f"Your name is {name}, u r {age} yo",
        "file_path": file_path,
    }

# make endpoint that 
# 1. accepts only pdf, doc docx txt files. If other file is given, return error 400 with message "File type not allowed"
# 2. accepts file not larger than 5 MB. If larger, return error 400 with message "File too large"

@app.post("/upload_img")

def upload_image(file: UploadFile = File(...)):
    allowed_extensions = {".pdf", ".doc", ".docx", ".txt"}
    file_ext = pathlib.Path(file.filename).suffix.lower()

    if file_ext not in allowed_extensions:
        raise HTTPException(status_code=400, detail="File type not allowed")

    # Check file size
    file.file.seek(0, os.SEEK_END)  # Move to the end of the file
    file_size = file.file.tell()  # Get the current position (size)
    file.file.seek(0)  # Reset the file pointer to the beginning

    if file_size > 5 * 1024 * 1024:  # 5 MB limit
        raise HTTPException(status_code=400, detail="File too large")

    safe_filename = os.path.basename(file.filename)
    file_path = os.path.join(appload_path, safe_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": f"Image uploaded successfully: {file_path}"}




