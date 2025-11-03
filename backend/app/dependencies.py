from fastapi import Depends, HTTPException, status
from app.auth import get_current_active_user
from app.models import User, UserRole


class RoleChecker:
    """
    Dependency class for checking user roles.
    Usage: Depends(RoleChecker([UserRole.ADMIN]))
    """
    
    def __init__(self, allowed_roles: list[UserRole]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: User = Depends(get_current_active_user)) -> User:
        """
        Check if user has required role
        
        Args:
            user: Current authenticated user
        
        Returns:
            User object if authorized
        
        Raises:
            HTTPException: If user doesn't have required role
        """
        if user.role not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required roles: {[role.value for role in self.allowed_roles]}"
            )
        return user


# Pre-defined role checkers for convenience
require_admin = RoleChecker([UserRole.ADMIN])

require_account_manager = RoleChecker([
    UserRole.ACCOUNT_MANAGER, 
    UserRole.ADMIN
])

require_delivery_manager = RoleChecker([
    UserRole.DELIVERY_MANAGER, 
    UserRole.ACCOUNT_MANAGER, 
    UserRole.ADMIN
])

require_project_manager = RoleChecker([
    UserRole.PROJECT_MANAGER, 
    UserRole.DELIVERY_MANAGER, 
    UserRole.ACCOUNT_MANAGER, 
    UserRole.ADMIN
])