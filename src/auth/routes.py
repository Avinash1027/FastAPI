from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.auth.schemas import UserCreateModel, UserModel, UserLoginModel
from .service import UserService
from src.db.main import get_session
from .utils import create_access_tokens,decode_token, verify_password
from datetime import timedelta



auth_router=APIRouter()
user_service= UserService()

REFRESH_TOKEN_EXPIRY= 2

@auth_router.post('/signup', response_model= UserModel, status_code=status.HTTP_201_CREATED)
async def create_user_account(user_data: UserCreateModel, session: AsyncSession = Depends(get_session)):
    username=user_data.username
    user_exists= await user_service.user_exists(username, session)
    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User already exists")
    new_user= await user_service.create_user(user_data, session)
    return new_user

@auth_router.post('/login')
async def login_user(user_data: UserLoginModel, session: AsyncSession = Depends(get_session)):
    username= user_data.username
    passwd=user_data.password
    user= await user_service.get_user(username, session)

    if user is not None:
        pass_valid= verify_password(passwd, user.password_hash)

        if pass_valid:
            access_token = create_access_tokens(
                user_data={
                    'email':user.email,
                    'user_uid': user.id
                }
            )
            refresh_token=create_access_tokens(
                user_data={
                    'email':user.email,
                    'user_uid': user.id
                },
                refresh=True,
                expiry=timedelta(days=REFRESH_TOKEN_EXPIRY)
            )

            return JSONResponse(
                content={
                    "message":"Login Successful",
                    "access_token":access_token,
                    "refresh_token": refresh_token,
                    "user": {
                        "email": user.email,
                        "uid": user.id
                    }
                }
            )
        
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=" Invalid Credentials")