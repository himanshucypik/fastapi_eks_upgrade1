from fastapi import FastAPI
from app.routes import eks

<<<<<<< HEAD
app = FastAPI()
app.include_router(eks.router, prefix="/eks")
=======
app = FastAPI(title="EKS Upgrade API")

app.include_router(eks.router, prefix="/eks", tags=["EKS Upgrade"])
>>>>>>> 2477a39 ( eks upgrade)
