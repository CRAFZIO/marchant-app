from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.dependencies.auth import get_current_user, require_admin
from app.services.user_service import UserService
from app.schemas.schemas import UserProfile, UserUpdate

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/profile", response_model=UserProfile)
async def get_profile(user = Depends(get_current_user)):
    return await UserService.get_user_profile(user.id)

@router.put("/update", response_model=UserProfile)
async def update_profile(data: UserUpdate, user = Depends(get_current_user)):
    update_data = data.dict(exclude_unset=True)
    # Blocked status can only be updated by admin, ignore it here if passed
    if "is_blocked" in update_data:
        del update_data["is_blocked"]
    return await UserService.update_user(user.id, update_data)
