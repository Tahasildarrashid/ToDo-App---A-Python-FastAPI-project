from fastapi import *
from todo_app.models import Todos

# need this when ever you create a post request 
from pydantic import *
from todo_app.database import *

# need this for dependency injection 
from typing import Annotated

# this is the ORM 
from sqlalchemy.orm import *

router = APIRouter(
    prefix="/todos",
    tags=["ToDo APP End points"]
)

# when u create this u need to import the pydantic
# this is basically when we are using post request
class TodoRequest(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=5)
    description: str = Field(min_length=10)
    priority: int = Field(gt=0)
    complete: bool

def dbConnection():
    db = SessionLocal()
    try:
        yield db

    finally:
        db.close()

db_dependency = Annotated[Session, Depends(dbConnection)]

# Depends here is used to add dependency injection
@router.get("/", status_code=status.HTTP_200_OK)
def read_all_data_from_db(db: db_dependency):
    return db.query(Todos).all()

@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
def read_data_from_db_by_ID(db: db_dependency, todo_id: int = Path(gt = 0)):
    result = db.query(Todos).filter(Todos.id == todo_id).first()
    if result is not None:
        return result
    raise HTTPException(status_code=404, details="Not Found")

@router.post("/add", status_code=status.HTTP_201_CREATED)
async def insert_data_in_db(db: db_dependency, todo_request :TodoRequest):
    result = Todos(**todo_request.dict())
    db.add(result)
    db.commit()
    
@router.put("/update/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_data_in_db(db: db_dependency, todo_id: int, todo_request: TodoRequest):
    result = db.query(Todos).filter(Todos.id == todo_id).first()
    if result is None:
        raise HTTPException(status_code=404, details="ID Not Found")
    
    result.title = todo_request.title
    result.description = todo_request.description
    result.priority = todo_request.priority
    result.complete = todo_request.complete

    db.add(result)
    db.commit()
    
@router.delete("/{todo_id}")
async def delete_data_from_db(db: db_dependency, todo_id: int):
    result = db.query(Todos).filter(Todos.id == todo_id).first()
    if result is None:
        raise HTTPException(404, details="ID Not Found")
    
    db.query(Todos).filter(Todos.id == todo_id).delete()
    db.commit()