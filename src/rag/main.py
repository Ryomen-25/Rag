from fastapi import FastAPI



from rag.routes import base


app = FastAPI()

app.include_router(base.base_router)