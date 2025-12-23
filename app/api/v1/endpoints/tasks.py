from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime

from app import schemas, models
from app.api import deps
from app.models.task import TaskStatus, TaskPriority
from app.services.task_service import task_service

router = APIRouter()

# Background task example
def log_task_activity(task_id: int, action: str):
    # Simulating a background job (e.g., sending email, logging analytics)
    print(f"Task {task_id} was {action} at {datetime.utcnow()}")

@router.get("/", response_model=List[schemas.Task])
def read_tasks(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve tasks.
    """
    tasks = task_service.get_multi(
        db, user=current_user, skip=skip, limit=limit, status=status, priority=priority
    )
    return tasks

@router.post("/", response_model=schemas.Task)
def create_task(
    *,
    db: Session = Depends(deps.get_db),
    task_in: schemas.TaskCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
    background_tasks: BackgroundTasks
) -> Any:
    """
    Create new task.
    """
    task = task_service.create(db, task_in=task_in, user_id=current_user.id)
    background_tasks.add_task(log_task_activity, task.id, "created")
    return task

@router.get("/{id}", response_model=schemas.Task)
def read_task(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get task by ID.
    """
    task = task_service.get(db, task_id=id, user=current_user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not accessible")
    return task

@router.put("/{id}", response_model=schemas.Task)
def update_task(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    task_in: schemas.TaskUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a task.
    """
    task = task_service.get(db, task_id=id, user=current_user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not accessible")
    
    # Check modification permissions (Owner/Admin) - Logic inside service for get handles visibility,
    # but strictly speaking simple viewers shouldn't update.
    # The 'get' logic handles "assigned_to == user.id OR admin".
    # Since "Assigned" means "Owner" in this simple model, it's fine.
    
    task = task_service.update(db, db_task=task, task_in=task_in)
    return task

@router.delete("/{id}", response_model=schemas.Task)
def delete_task(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a task.
    """
    task = task_service.get(db, task_id=id, user=current_user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not accessible")
    task = task_service.delete(db, db_task=task)
    return task

@router.patch("/{id}/status", response_model=schemas.Task)
def update_task_status(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    status: TaskStatus,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update task status (Workflow transition).
    """
    task = task_service.get(db, task_id=id, user=current_user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not accessible")
    
    # Here you would add distinct workflow logic if needed (e.g. check previous status)
    
    task = task_service.update_status(db, db_task=task, status=status)
    return task
