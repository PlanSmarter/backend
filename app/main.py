from fastapi import FastAPI


app = FastAPI(
    title="PlanSmarter",
    description="Plan and study better, track yourself and motivate when you tired with this app",
    
)

@app.get("/")
def hello_world():
    return {"message": "Hello Localhost"}



