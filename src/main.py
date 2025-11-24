from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.infra.api.routers.menu_process import router as menu_process_router

app = FastAPI()

app.include_router(menu_process_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}
