from fastapi import FastAPI # type: ignore
from todo_app import models
from todo_app.database import *
from todo_app.routers import auth, todos

app = FastAPI()

# help create the database and tables mentioned in the models.py
models.Base.metadata.create_all(bind=engine)

# what ever is there in the auth.router will be displayed here
app.include_router(auth.router)

#what ever is there in the todos.router will be displayed here
app.include_router(todos.router)




