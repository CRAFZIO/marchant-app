from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_user
from app.schemas.schemas import UserProfile

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/verify", response_model=UserProfile)
async def verify_auth(user = Depends(get_current_user)):
    # This route just verifies the token and returns the profile
    from app.services.user_service import UserService
    return await UserService.get_user_profile(user.id)
