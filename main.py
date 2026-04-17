from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your React URL
    allow_methods=["*"],
    allow_headers=["*"],
)






# 1. Schema define karein
class UserSchema(BaseModel):
    # EmailStr check karega ki email sahi format mein hai (e.g. @ laga hai ya nahi)
    email: str 
    # Field(min_length=8) ensure karega ki password kam se kam 8 characters ka ho
    password: str 

# Fake Database
users_db = []

@app.post("/signup")
def signup(user: UserSchema):
    # Check if email exists
    for u in users_db:
        if u["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    # Data save karein (Dict mein convert karke)
    users_db.append(user.model_dump()) 
    return {"message": "User created", "data": user}


# 2. Login Function
@app.post("/login")
def login(user: UserSchema):
    # users_db mein dhoond rahe hain match
    for stored_user in users_db:
        # Check: Kya email aur password dono sahi hain?
        if stored_user["email"] == user.email and stored_user["password"] == user.password:
            return {"message": f"Login successful! Welcome {user.email}"}
    
    # Agar pura loop khatam ho gaya aur match nahi mila
    raise HTTPException(status_code=401, detail="Invalid email or password")

@app.get("/")
def home():
    return {"message": "Data received!"}