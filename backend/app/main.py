from app.routes import auth, students;
import FastAPI from '../venv/Lib/site-packages/fastapi'; 
app = FastAPI(title="Career Guidance API")

# include routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(students.router, prefix="/students", tags=["Students"])

@app.get("/")
def root():
    return {"message": "Career Guidance API is running 🚀"}



