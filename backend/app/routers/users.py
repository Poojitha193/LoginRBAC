from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import User, UserRole
from app.schemas import User as UserSchema, UserCreate, UserUpdate
from app.auth import get_password_hash, get_current_active_user
from app.dependencies import require_admin, require_account_manager

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/", response_model=List[UserSchema])
async def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_account_manager)
):
    """
    Get all users - Only Account Managers and Admins can access
    
    Args:
        db: Database session
        current_user: Current authenticated user (with required role)
    
    Returns:
        List of all users
    """
    users = db.query(User).all()
    return users


@router.get("/me", response_model=UserSchema)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get current user information - Any authenticated user can access
    
    Args:
        current_user: Current authenticated user
    
    Returns:
        Current user information
    """
    return current_user


@router.post("/", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Create a new user - Only Admins can create users
    
    Args:
        user_data: New user data
        db: Database session
        current_user: Current authenticated user (must be admin)
    
    Returns:
        Created user information
    
    Raises:
        HTTPException: If email already exists
    """
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username already exists
    existing_username = db.query(User).filter(User.username == user_data.username).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create new user
    new_user = User(
        email=user_data.email,
        username=user_data.username,
        hashed_password=get_password_hash(user_data.password),
        role=user_data.role,
        is_active=True
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


@router.put("/{user_id}", response_model=UserSchema)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Update user information - Only Admins can update users
    
    Args:
        user_id: ID of user to update
        user_data: Updated user data
        db: Database session
        current_user: Current authenticated user (must be admin)
    
    Returns:
        Updated user information
    
    Raises:
        HTTPException: If user not found
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update only provided fields
    if user_data.email is not None:
        user.email = user_data.email
    if user_data.username is not None:
        user.username = user_data.username
    if user_data.role is not None:
        user.role = user_data.role
    if user_data.is_active is not None:
        user.is_active = user_data.is_active
    
    db.commit()
    db.refresh(user)
    
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """
    Delete a user - Only Admins can delete users
    
    Args:
        user_id: ID of user to delete
        db: Database session
        current_user: Current authenticated user (must be admin)
    
    Returns:
        None (204 No Content)
    
    Raises:
        HTTPException: If user not found or trying to delete self
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    
    return None