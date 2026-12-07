
from fastapi import FastAPI, Request, Depends, Form,APIRouter
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from dependences import get_db
from database import engine, Base
from models import User,Pet,PetProductFood

app = FastAPI()

Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")



@app.get("/")
def home(req: Request, db: Session = Depends(get_db)):
    users = db.query(User).all()
    pets = db.query(Pet).all()
    products = db.query(PetProductFood).all()

    
    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
        "users": users,
        "pets": pets,
        "products": products
         }
    )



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
    phone: str = Form(""),
    address: str = Form(""),
    image: str = Form(""),
    db: Session = Depends(get_db)
):
    new_user = User(
        name=name,
        email=email,
        password=password,
        phone=phone,
        address=address,
        image=image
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
    password: str = Form(""),
    phone: str = Form(""),
    address: str = Form(""),
    image: str = Form(""),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.user_id == user_id
    ).first()

    if user:
        user.name = name
        user.email = email

        # Update password only if a new password is entered
        if password:
            user.password = password

        user.phone = phone
        user.address = address
        user.image = image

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



# ---------------- PETS CRUD ----------------

# READ - Display all pets
@app.get("/pets")
def pets(request: Request, db: Session = Depends(get_db)):
    all_pets = db.query(Pet).all()

    return templates.TemplateResponse(
        request=request,
        name="pets.html",
        context={"pets": all_pets}
    )


# CREATE - Display add pet form
@app.get("/add_pet")
def add_pet_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add_pet.html",
        context={}
    )


# CREATE - Save pet details
@app.post("/add_pet")
def add_pet(
    pet_name: str = Form(),
    pet_type: str = Form(),
    breed: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    image_url: str = Form(),
    db: Session = Depends(get_db)
):
    new_pet = Pet(
        pet_name=pet_name,
        pet_type=pet_type,
        breed=breed,
        age=age,
        gender=gender,
        image_url=image_url
    )

    db.add(new_pet)
    db.commit()

    return RedirectResponse("/pets", status_code=303)


# UPDATE - Display edit pet form
@app.get("/edit_pet/{pet_id}")
def edit_pet_page(
    pet_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    pet = db.query(Pet).filter(
        Pet.pet_id == pet_id
    ).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_pet.html",
        context={"pet": pet}
    )


# UPDATE - Save updated pet details
@app.post("/edit_pet/{pet_id}")
def edit_pet(
    pet_id: int,
    pet_name: str = Form(...),
    pet_type: str = Form(...),
    breed: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    image_url: str = Form(""),
    db: Session = Depends(get_db)
):
    pet = db.query(Pet).filter(
        Pet.pet_id == pet_id
    ).first()

    if pet:
        pet.pet_name = pet_name
        pet.pet_type = pet_type
        pet.breed = breed
        pet.age = age
        pet.gender = gender
        pet.image_url = image_url

        db.commit()

    return RedirectResponse("/pets", status_code=303)


# DELETE - Delete pet
@app.get("/delete_pet/{pet_id}")
def delete_pet(
    pet_id: int,
    db: Session = Depends(get_db)
):
    pet = db.query(Pet).filter(
        Pet.pet_id == pet_id
    ).first()

    if pet:
        db.delete(pet)
        db.commit()

    return RedirectResponse("/pets", status_code=303)



# ---------------- PRODUCTS & FOOD CRUD ----------------

# READ - Display all products
@app.get("/products")
def products(request: Request, db: Session = Depends(get_db)):
    all_products = db.query(PetProductFood).all()

    return templates.TemplateResponse(
        request=request,
        name="products.html",
        context={"products": all_products}
    )


# CREATE - Display add product form
@app.get("/add_product")
def add_product_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add_product.html",
        context={}
    )


# CREATE - Save product details
@app.post("/add_product")
def add_product(
    product_name: str = Form(...),
    category: str = Form(...),
    description: str = Form(...),
    quantity: int = Form(...),
    price: float = Form(...),
    image_url: str = Form(""),
    db: Session = Depends(get_db)
):
    new_product = PetProductFood(
        product_name=product_name,
        category=category,
        description=description,
        quantity=quantity,
        price=price,
        image_url=image_url
    )

    db.add(new_product)
    db.commit()

    return RedirectResponse("/products", status_code=303)


# UPDATE - Display edit product form
@app.get("/edit_product/{product_id}")
def edit_product_page(
    product_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    product = db.query(PetProductFood).filter(
        PetProductFood.product_id == product_id
    ).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_product.html",
        context={"product": product}
    )


# UPDATE - Save updated product details
@app.post("/edit_product/{product_id}")
def edit_product(
    product_id: int,
    product_name: str = Form(...),
    category: str = Form(...),
    description: str = Form(...),
    quantity: int = Form(...),
    price: float = Form(...),
    image_url: str = Form(""),
    db: Session = Depends(get_db)
):
    product = db.query(PetProductFood).filter(
        PetProductFood.product_id == product_id
    ).first()

    if product:
        product.product_name = product_name
        product.category = category
        product.description = description
        product.quantity = quantity
        product.price = price
        product.image_url = image_url

        db.commit()

    return RedirectResponse("/products", status_code=303)


# DELETE - Delete product
@app.get("/delete_product/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(PetProductFood).filter(
        PetProductFood.product_id == product_id
    ).first()

    if product:
        db.delete(product)
        db.commit()

    return RedirectResponse("/products", status_code=303)

    
  