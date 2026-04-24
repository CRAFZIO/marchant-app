from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.dependencies.auth import require_admin
from app.services.user_service import UserService
from app.schemas.schemas import UserProfile

from app.services.admin_service import AdminService
from app.schemas.schemas import UserProfile

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/stats")
async def get_stats(admin = Depends(require_admin)):
    return AdminService.get_global_stats()

@router.get("/users")
async def get_all_users(admin = Depends(require_admin)):
    return AdminService.get_all_users()

@router.get("/users/{user_id}")
async def get_user_details(user_id: str, admin = Depends(require_admin)):
    return AdminService.get_user_details(user_id)

@router.get("/inventory")
async def get_global_inventory(admin = Depends(require_admin)):
    return AdminService.get_global_inventory()

@router.get("/logs")
async def get_activity_logs(admin = Depends(require_admin)):
    return AdminService.get_activity_logs()

@router.put("/block/{user_id}")
async def block_user(user_id: str, is_blocked: bool, admin = Depends(require_admin)):
    return await UserService.block_user(user_id, is_blocked)

@router.delete("/delete/{user_id}")
async def delete_user(user_id: str, admin = Depends(require_admin)):
    await UserService.delete_user(user_id)
    return {"message": "User deleted successfully"}
