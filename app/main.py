from fastapi import FastAPI, Depends
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.database import get_db
from app.routes import book, user, auth
from app.core.handlers import register_handlers
app = FastAPI()
register_handlers(app)

app.include_router(book.router)
app.include_router(user.router)
app.include_router(auth.router)

# @app.get("/health")
# def health(db:Session = Depends(get_db)):
#     db.execute(text("SELECT 1"))
#     return {"database": "healthy"}
@app.get("/health")
def health(db: Annotated[Session, Depends(get_db)]):
    result = db.execute(text("SELECT 1")).scalar()
    return {"database": "ok", "result": result}
