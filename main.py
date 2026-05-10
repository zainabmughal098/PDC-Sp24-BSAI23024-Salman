from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

app = FastAPI()

# Fake database
DOCUMENT = {
    "id": 1,
    "content": "Initial Content",
    "version": 1
}

# -----------------------------------
# Middleware Header
# -----------------------------------
@app.middleware("http")
async def add_student_header(request: Request, call_next):

    response = await call_next(request)

    response.headers["X-Student-ID"] = "BSAI23024"

    return response

# -----------------------------------
# Request Body Model
# -----------------------------------
class UpdateRequest(BaseModel):
    content: str
    version: int

# -----------------------------------
# GET Document
# -----------------------------------
@app.get("/document")
def get_document():
    return DOCUMENT

# -----------------------------------
# UPDATE Document
# -----------------------------------
@app.put("/document")
def update_document(data: UpdateRequest):

    global DOCUMENT

    # Version Checking
    if data.version != DOCUMENT["version"]:

        raise HTTPException(
            status_code=409,
            detail="Conflict detected! Document already updated."
        )

    # Update content
    DOCUMENT["content"] = data.content

    # Increase version
    DOCUMENT["version"] += 1

    return {
        "message": "Document updated successfully",
        "document": DOCUMENT
    }