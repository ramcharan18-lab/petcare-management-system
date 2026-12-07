
from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from dependences import get_db
from database import engine, Base
from models import User, Pet, PetProductFood


templates = Jinja2Templates(directory="templates")

# ---------------- USERS CRUD ----------------

# READ - Display all users
@app.get("/users")
def users(request: Request, db: Session = Depends(get_db)):
    all_users = db.query(User).all()

    return templates.TemplateResponse(
        request=request,
        name="users.html",
        context={"users": all_users}
    )


# CREATE - Display add user form
@app.get("/add_user")
def add_user_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add_user.html",
        context={}
    )


# CREATE - Save user details
@app.post("/add_user")
def add_user(
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    db: Session = Depends(get_db)
):
    new_user = User(
        name=name,
        email=email,
        password=password,
        phone=phone,
        address=address
    )

    db.add(new_user)
    db.commit()

    return RedirectResponse(
        url="/users",
        status_code=303
    )


# UPDATE - Display edit form
@app.get("/edit_user/{user_id}")
def edit_user_page(
    user_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.user_id == user_id
    ).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_user.html",
        context={"user": user}
    )


# UPDATE - Save updated details
@app.post("/edit_user/{user_id}")
def edit_user(
    user_id: int,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.user_id == user_id
    ).first()

    if user:
        user.name = name
        user.email = email
        user.password = password
        user.phone = phone
        user.address = address

        db.commit()

    return RedirectResponse(
        url="/users",
        status_code=303
    )


# DELETE - Delete user
@app.get("/delete_user/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.user_id == user_id
    ).first()

    if user:
        db.delete(user)
        db.commit()

    return RedirectResponse(
        url="/users",
        status_code=303
    )