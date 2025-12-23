from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.task import Task, TaskStatus, TaskPriority
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.user import User

class TaskService:
    def get_multi(
        self, 
        db: Session, 
        user: User, 
        skip: int = 0, 
        limit: int = 100,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None
    ) -> List[Task]:
        query = db.query(Task)
        if user.role != "admin":
            query = query.filter(Task.assigned_to == user.id)
        
        if status:
            query = query.filter(Task.status == status)
        if priority:
            query = query.filter(Task.priority == priority)
            
        return query.offset(skip).limit(limit).all()

    def create(self, db: Session, task_in: TaskCreate, user_id: int) -> Task:
        db_task = Task(
            title=task_in.title,
            description=task_in.description,
            status=task_in.status,
            priority=task_in.priority,
            due_date=task_in.due_date,
            assigned_to=user_id,
        )
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task

    def get(self, db: Session, task_id: int, user: User) -> Optional[Task]:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return None
        if user.role != "admin" and task.assigned_to != user.id:
            return None # Or raise permission error, but None handles "not found for this user"
        return task

    def update(self, db: Session, db_task: Task, task_in: TaskUpdate) -> Task:
        update_data = task_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)
        
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task

    def delete(self, db: Session, db_task: Task) -> Task:
        db.delete(db_task)
        db.commit()
        return db_task
    
    def update_status(self, db: Session, db_task: Task, status: TaskStatus) -> Task:
        db_task.status = status
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task

task_service = TaskService()
