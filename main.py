"""
Smart AI-Powered College Chatbot - Main FastAPI Application
"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
from datetime import datetime
from sqlalchemy.orm import Session
import os
import sys

from database import get_db
from database_init import init_db
from services.auth_service import AuthService
from services.chatbot_service import ChatbotService
from services.student_portal_service import StudentPortalService
from services.admin_service import AdminService
from services.event_service import EventService
from services.evaluation_service import EvaluationService
from models.schemas import (
    ChatRequest, ChatResponse, LoginRequest, LoginResponse,
    StudentInfo, AttendanceResponse, MarksResponse,
    AdminUploadMarksRequest, AdminUploadAttendanceRequest,
    AdminCreateEventRequest, AdminResponse, Event, EventListResponse
)

app = FastAPI(
    title="Smart College Chatbot API",
    description="AI-Powered Chatbot for College Information and Student Portal Access",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (frontend build)
# Determine if running as executable or script
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    base_path = sys._MEIPASS
    frontend_path = os.path.join(base_path, 'frontend_dist')
else:
    # Running as script
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    frontend_path = os.path.join(base_path, 'frontend', 'dist')

# Mount static files if frontend build exists
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=os.path.join(frontend_path, "assets")), name="static")
    
    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        """Serve frontend files, fallback to index.html for SPA routing"""
        # Don't serve API routes
        if full_path.startswith("api"):
            raise HTTPException(status_code=404, detail="Not found")
        
        file_path = os.path.join(frontend_path, full_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
        # For SPA routing, return index.html
        index_path = os.path.join(frontend_path, "index.html")
        if os.path.exists(index_path):
            return FileResponse(index_path)
        raise HTTPException(status_code=404, detail="Not found")

security = HTTPBearer()
auth_service = AuthService()
chatbot_service = ChatbotService()
portal_service = StudentPortalService()
admin_service = AdminService()
event_service = EventService()
evaluation_service = EvaluationService()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """Verify JWT token and return user info"""
    token = credentials.credentials
    user = auth_service.verify_token(token, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    return user


async def get_admin_user(current_user: dict = Depends(get_current_user)):
    """Verify user is admin"""
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


@app.get("/")
async def root():
    return {
        "message": "Smart College Chatbot API",
        "version": "1.0.0",
        "status": "running"
    }


@app.post("/api/auth/login", response_model=LoginResponse)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """User authentication endpoint"""
    user = auth_service.authenticate(login_data.username, login_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    token = auth_service.create_token(user)
    return LoginResponse(
        access_token=token,
        token_type="bearer",
        user=user
    )


@app.post("/api/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Main chatbot endpoint - processes user queries (text, voice, or image)"""
    try:
        response = await chatbot_service.process_query(
            query=request.query,
            user_id=current_user["user_id"],
            session_id=request.session_id,
            modality=request.modality,
            image_data=request.image_data,
            db=db
        )
        return response
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing query: {str(e)}"
        )


@app.get("/api/student/info", response_model=StudentInfo)
async def get_student_info(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get student profile information"""
    info = portal_service.get_student_info(current_user["user_id"], db)
    return info


@app.get("/api/student/attendance", response_model=AttendanceResponse)
async def get_attendance(
    subject: Optional[str] = None,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get student attendance records"""
    attendance = portal_service.get_attendance(
        current_user["user_id"],
        db,
        subject=subject
    )
    return attendance


@app.get("/api/student/marks", response_model=MarksResponse)
async def get_marks(
    subject: Optional[str] = None,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get student marks/grades - current semester only"""
    marks = portal_service.get_marks(
        current_user["user_id"],
        db,
        subject=subject
    )
    return marks


@app.get("/api/student/timetable")
async def get_timetable(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get student timetable"""
    timetable = portal_service.get_timetable(current_user["user_id"], db)
    return timetable


@app.get("/api/student/exams")
async def get_exam_schedule(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get exam schedule"""
    exams = portal_service.get_exam_schedule(current_user["user_id"], db)
    return exams


# Event Endpoints
@app.get("/api/events", response_model=EventListResponse)
async def get_events(
    category: Optional[str] = None,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all events, optionally filtered by category"""
    events = event_service.get_all_events(db, category=category)
    return EventListResponse(events=events, total=len(events))


@app.get("/api/events/{event_id}", response_model=Event)
async def get_event(
    event_id: str,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific event by ID"""
    event = event_service.get_event_by_id(event_id, db)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    return event


# Admin Endpoints
@app.post("/api/admin/upload-marks", response_model=AdminResponse)
async def upload_marks(
    marks_data: AdminUploadMarksRequest,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Upload student marks (admin only) - can add new subject or update existing"""
    return admin_service.upload_marks(marks_data, db)


@app.post("/api/admin/upload-attendance", response_model=AdminResponse)
async def upload_attendance(
    attendance_data: AdminUploadAttendanceRequest,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Upload student attendance (admin only) - can add new subject or update existing"""
    return admin_service.upload_attendance(attendance_data, db)


@app.post("/api/admin/events", response_model=Event)
async def create_event(
    event_data: AdminCreateEventRequest,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Create a new event (admin only)"""
    return event_service.create_event(event_data, db)


@app.delete("/api/admin/events/{event_id}", response_model=AdminResponse)
async def delete_event(
    event_id: str,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Delete an event (admin only)"""
    success = event_service.delete_event(event_id, db)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    return AdminResponse(success=True, message="Event deleted successfully")


@app.put("/api/admin/events/{event_id}", response_model=Event)
async def update_event(
    event_id: str,
    event_data: AdminCreateEventRequest,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Update an event (admin only)"""
    event = event_service.update_event(event_id, event_data, db)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    return event


@app.get("/api/admin/students")
async def get_all_students(
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get list of all students (admin only)"""
    return admin_service.get_all_students(db)


@app.get("/api/admin/students/{student_id}")
async def get_student_details(
    student_id: str,
    admin_user: dict = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get detailed student information with marks and attendance (admin only)"""
    student = admin_service.get_student_by_id(student_id, db)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return student


@app.get("/api/admin/metrics")
async def get_metrics(
    admin_user: dict = Depends(get_admin_user)
):
    """Get system evaluation metrics (admin only)"""
    return evaluation_service.get_metrics_summary()


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    try:
        from database_init import init_db
        init_db()
    except Exception as e:
        pass

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
