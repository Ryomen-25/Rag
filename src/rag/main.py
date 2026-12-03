from fastapi import FastAPI
from rag.routes import base
from rag.routes import data


app = FastAPI()

app.include_router(base.base_router)
app.include_router(data.data_router)