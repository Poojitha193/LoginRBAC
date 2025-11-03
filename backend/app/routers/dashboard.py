from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth import get_current_active_user
from app.models import User
from typing import List, Dict, Any
from datetime import datetime, timedelta
import random  # For demo data, replace with real data in production

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("/stats")
async def get_dashboard_stats(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get overview statistics for the dashboard
    """
    # In a real application, you would query your database for these metrics
    # This is demo data
    return {
        "projects": {
            "total": 12,
            "active": 8,
            "completed": 4
        },
        "tasks": {
            "total": 48,
            "pending": 15,
            "in_progress": 25,
            "completed": 8
        },
        "team": {
            "total_members": 24,
            "active_today": 18
        },
        "activities": {
            "today": 34,
            "this_week": 156
        }
    }

@router.get("/recent-activities")
async def get_recent_activities(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[Dict[str, Any]]:
    """
    Get recent activities for the dashboard
    """
    # Demo data - replace with actual database queries
    activities = []
    for i in range(5):
        activities.append({
            "id": i + 1,
            "type": random.choice(["project_update", "task_completed", "member_joined"]),
            "description": f"Activity {i + 1}",
            "timestamp": (datetime.now() - timedelta(hours=i)).isoformat(),
            "status": random.choice(["completed", "in_progress", "pending"])
        })
    return activities

@router.get("/project-analytics")
async def get_project_analytics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get project analytics data
    """
    # Demo data - replace with actual analytics calculations
    return {
        "completion_rate": {
            "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "data": [65, 75, 70, 80, 85, 90]
        },
        "task_distribution": {
            "labels": ["Planning", "Development", "Testing", "Deployment"],
            "data": [20, 45, 25, 10]
        },
        "team_performance": {
            "labels": ["Team A", "Team B", "Team C", "Team D"],
            "data": [85, 75, 90, 80]
        }
    }

@router.get("/team-metrics")
async def get_team_metrics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Get team performance metrics
    """
    return {
        "productivity": {
            "current_week": 85,
            "previous_week": 80,
            "trend": "up"
        },
        "task_completion": {
            "on_time": 90,
            "delayed": 10
        },
        "active_projects": [
            {"name": "Project A", "progress": 75},
            {"name": "Project B", "progress": 60},
            {"name": "Project C", "progress": 45},
            {"name": "Project D", "progress": 90}
        ]
    }