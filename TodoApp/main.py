from fastapi import FastAPI, Request, status
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

from TodoApp.database import engine
from TodoApp.models import Base
from TodoApp.routers import auth, todos, admin, users
app = FastAPI()

# DB tables
Base.metadata.create_all(bind=engine)

# Static files
app.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")


@app.get("/")
def root():
    return RedirectResponse(
        url="/todos/todo-page",
        status_code=status.HTTP_302_FOUND
    )


@app.get("/healthy")
def health_check():
    return {"status": "healthy"}


# Routers
app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)
