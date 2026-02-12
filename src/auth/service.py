from .models import User
from .schemas import UserCreateModel
from sqlalchemy.ext.asyncio import AsyncSession
from .utils import generate_passwd_hash, verify_password
from sqlalchemy import select
from fastapi.exceptions import HTTPException
class UserService:
    async def get_user(self, username: str, session: AsyncSession):
        statement= select(User).where(User.username==username)
        result= await session.execute(statement)

        return result.scalars().first()
    
    async def user_exists(self, username: str, session: AsyncSession):
        user=await self.get_user(username, session)
        return False if user is None else True
# signup 
    async def create_user(self, user: UserCreateModel,session: AsyncSession):
        user_dict= user.model_dump()
        user_add_db=User(**user_dict)
        user_add_db.password_hash=generate_passwd_hash(user.password)
        session.add(user_add_db)
        await session.commit()
        await session.refresh(user_add_db)
        return user_add_db

    