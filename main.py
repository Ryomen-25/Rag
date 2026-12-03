from fastapi import FastAPI



app = FastAPI()


@app.get("/")
async def root():
    return {
        "health": "app is working"
    }