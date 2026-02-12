from pydantic import BaseModel, Field, EmailStr


class UserCreateModel(BaseModel):
    username: str = Field(..., description=" Add your username", max_length=8)
    email: EmailStr = Field(description="Enter your email")
    password: str = Field(..., description="Enter your password", exclude=True, min_length=8)

class UserLoginModel(BaseModel):
    username: str = Field(..., description=" Add your username", max_length=8)
    password: str = Field(..., description="Enter your password", exclude=True, min_length=8)

class UserModel(BaseModel):
    id: int = Field(...)
    username: str = Field(..., description=" Add your username", max_length=8)
    email: EmailStr = Field(description="Enter your email")
    is_verfied: bool= Field(default=False)
