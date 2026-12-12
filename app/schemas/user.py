from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    name: str
    age: int
    email: str | None = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    email: str | None = None

