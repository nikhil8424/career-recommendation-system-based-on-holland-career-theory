from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
from contextlib import asynccontextmanager
from app.database.database import create_tables
from app.routers import auth, quiz, recommendations, chatbot, resources, dashboard

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    create_tables()
    print("🚀 Career Guidance System started successfully!")
    print("📖 API Documentation: http://localhost:8000/docs")
    yield
    # Shutdown (if needed)

# Create FastAPI app
app = FastAPI(
    title="AI Career Guidance System",
    description="Comprehensive career guidance platform for Grade 10 students",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(quiz.router, prefix="/api/quiz", tags=["Quiz"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["Recommendations"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["Chatbot"])
app.include_router(resources.router, prefix="/api/resources", tags=["Resources"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])

# Create static files directory if it doesn't exist
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return {
        "message": "AI Career Guidance System API",
        "version": "1.0.0",
        "status": "active",
        "documentation": "/docs"
    }

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
