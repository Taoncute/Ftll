from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.models import User
from app.schemas import DashboardResponse

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

@router.get("", response_model=DashboardResponse)
def dashboard(current_user: User = Depends(get_current_user)):
    return DashboardResponse(message="Dashboard API is ready", user_email=current_user.email)
