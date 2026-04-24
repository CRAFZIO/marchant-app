from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_user
from app.services.dashboard_service import DashboardService
from app.schemas.schemas import DashboardStats

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/", response_model=DashboardStats)
async def get_dashboard_stats(user = Depends(get_current_user)):
    return await DashboardService.get_stats(user.id)
