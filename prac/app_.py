from fastapi import FastAPI, Query, Path, status
from pydantic import BaseModel, ConfigDict


app = FastAPI()

@app.get("/number")
def return_number(number: int = Query(..., description="A number to return")):
    return {"number": number}

@app.get("/square/{number}")
def square_number(number: int = Path(..., description="A number to square")):
    return {"square": number ** 2}

class NumberModel(BaseModel):
    a: int
    b: int

class NumberResponse(NumberModel):
    model_config = ConfigDict(from_attributes=True)
 

@app.post("/model", response_model=NumberResponse, status_code=status.HTTP_201_CREATED)
def create_model(model: NumberModel):
    return model