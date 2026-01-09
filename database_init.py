"""
Database Initialization Script
Creates tables and populates with initial data
"""
from database import engine, Base, SessionLocal
from models.database_models import User, Student, Attendance, Marks, Timetable, ExamSchedule, Event
import hashlib
from datetime import datetime

def hash_password(password: str) -> str:
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    """Initialize database with tables and sample data"""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).count() > 0:
            return
        
        # Create Users (17 students + 3 admins)
        users_data = [
            # CS Students
            {"user_id": "arjun.patel", "username": "arjun.patel", "password": "Arjun@2024", "name": "Arjun Patel", "role": "student", "department": "Computer Science", "semester": "6", "email": "arjun.patel@rvu.edu.in", "phone": "+91-9876543210"},
            {"user_id": "sneha.reddy", "username": "sneha.reddy", "password": "Sneha#123", "name": "Sneha Reddy", "role": "student", "department": "Computer Science", "semester": "6", "email": "sneha.reddy@rvu.edu.in", "phone": "+91-9876543211"},
            {"user_id": "vikram.singh", "username": "vikram.singh", "password": "Vikram$456", "name": "Vikram Singh", "role": "student", "department": "Computer Science", "semester": "5", "email": "vikram.singh@rvu.edu.in", "phone": "+91-9876543212"},
            {"user_id": "priya.sharma", "username": "priya.sharma", "password": "Priya!789", "name": "Priya Sharma", "role": "student", "department": "Computer Science", "semester": "4", "email": "priya.sharma@rvu.edu.in", "phone": "+91-9876543213"},
            {"user_id": "rahul.kumar", "username": "rahul.kumar", "password": "Rahul@321", "name": "Rahul Kumar", "role": "student", "department": "Computer Science", "semester": "3", "email": "rahul.kumar@rvu.edu.in", "phone": "+91-9876543214"},
            {"user_id": "ananya.desai", "username": "ananya.desai", "password": "Ananya#654", "name": "Ananya Desai", "role": "student", "department": "Computer Science", "semester": "6", "email": "ananya.desai@rvu.edu.in", "phone": "+91-9876543215"},
            {"user_id": "karthik.iyer", "username": "karthik.iyer", "password": "Karthik$987", "name": "Karthik Iyer", "role": "student", "department": "Computer Science", "semester": "5", "email": "karthik.iyer@rvu.edu.in", "phone": "+91-9876543216"},
            # EC Students
            {"user_id": "meera.nair", "username": "meera.nair", "password": "Meera@147", "name": "Meera Nair", "role": "student", "department": "Electronics", "semester": "6", "email": "meera.nair@rvu.edu.in", "phone": "+91-9876543217"},
            {"user_id": "aditya.rao", "username": "aditya.rao", "password": "Aditya#258", "name": "Aditya Rao", "role": "student", "department": "Electronics", "semester": "4", "email": "aditya.rao@rvu.edu.in", "phone": "+91-9876543218"},
            {"user_id": "divya.menon", "username": "divya.menon", "password": "Divya$369", "name": "Divya Menon", "role": "student", "department": "Electronics", "semester": "5", "email": "divya.menon@rvu.edu.in", "phone": "+91-9876543219"},
            {"user_id": "rohan.joshi", "username": "rohan.joshi", "password": "Rohan!741", "name": "Rohan Joshi", "role": "student", "department": "Electronics", "semester": "3", "email": "rohan.joshi@rvu.edu.in", "phone": "+91-9876543220"},
            # ME Students
            {"user_id": "neha.gupta", "username": "neha.gupta", "password": "Neha@852", "name": "Neha Gupta", "role": "student", "department": "Mechanical Engineering", "semester": "6", "email": "neha.gupta@rvu.edu.in", "phone": "+91-9876543221"},
            {"user_id": "siddharth.malhotra", "username": "siddharth.malhotra", "password": "Siddharth#963", "name": "Siddharth Malhotra", "role": "student", "department": "Mechanical Engineering", "semester": "4", "email": "siddharth.malhotra@rvu.edu.in", "phone": "+91-9876543222"},
            {"user_id": "isha.kapoor", "username": "isha.kapoor", "password": "Isha$159", "name": "Isha Kapoor", "role": "student", "department": "Mechanical Engineering", "semester": "5", "email": "isha.kapoor@rvu.edu.in", "phone": "+91-9876543223"},
            # CE Students
            {"user_id": "aman.verma", "username": "aman.verma", "password": "Aman@753", "name": "Aman Verma", "role": "student", "department": "Civil Engineering", "semester": "6", "email": "aman.verma@rvu.edu.in", "phone": "+91-9876543224"},
            {"user_id": "kavya.srinivasan", "username": "kavya.srinivasan", "password": "Kavya#951", "name": "Kavya Srinivasan", "role": "student", "department": "Civil Engineering", "semester": "4", "email": "kavya.srinivasan@rvu.edu.in", "phone": "+91-9876543225"},
            {"user_id": "rishabh.tiwari", "username": "rishabh.tiwari", "password": "Rishabh$357", "name": "Rishabh Tiwari", "role": "student", "department": "Civil Engineering", "semester": "5", "email": "rishabh.tiwari@rvu.edu.in", "phone": "+91-9876543226"},
            # Admins
            {"user_id": "admin.principal", "username": "admin.principal", "password": "Admin@2024", "name": "Dr. Ramesh Kumar", "role": "admin", "department": "Administration", "email": "principal@rvu.edu.in"},
            {"user_id": "admin.faculty", "username": "admin.faculty", "password": "Faculty#2024", "name": "Dr. Anil Kumar", "role": "admin", "department": "Computer Science", "email": "anil.kumar@rvu.edu.in"},
            {"user_id": "admin.events", "username": "admin.events", "password": "Events$2024", "name": "Dr. Sunita Rao", "role": "admin", "department": "Student Affairs", "email": "sunita.rao@rvu.edu.in"},
        ]
        
        for user_data in users_data:
            user = User(
                user_id=user_data["user_id"],
                username=user_data["username"],
                password_hash=hash_password(user_data["password"]),
                name=user_data["name"],
                role=user_data["role"],
                department=user_data.get("department"),
                semester=user_data.get("semester"),
                email=user_data.get("email"),
                phone=user_data.get("phone")
            )
            db.add(user)
        
        db.commit()
        
        # Create Students with 6th semester data
        students_data = [
            # CS Semester 6
            {"student_id": "RVU2021CS001", "user_id": "arjun.patel", "name": "Arjun Patel", "department": "Computer Science", "semester": "6", "email": "arjun.patel@rvu.edu.in", "phone": "+91-9876543210", "enrollment_date": "2021-08-15",
             "subjects": ["Software Engineering", "Web Technologies", "Machine Learning", "Cloud Computing", "Project Management", "Elective I"],
             "attendance": {"Software Engineering": (60, 55), "Web Technologies": (58, 53), "Machine Learning": (62, 58), "Cloud Computing": (59, 56), "Project Management": (30, 28), "Elective I": (45, 42)},
             "marks": {"Software Engineering": (18, 72, 90, "A", 3), "Web Technologies": (19, 75, 94, "A", 3), "Machine Learning": (17, 68, 85, "A", 3), "Cloud Computing": (20, 78, 98, "A+", 3), "Project Management": (18, 70, 88, "A", 2), "Elective I": (19, 73, 92, "A", 3)}},
            {"student_id": "RVU2021CS002", "user_id": "sneha.reddy", "name": "Sneha Reddy", "department": "Computer Science", "semester": "6", "email": "sneha.reddy@rvu.edu.in", "phone": "+91-9876543211", "enrollment_date": "2021-08-15",
             "subjects": ["Software Engineering", "Web Technologies", "Machine Learning", "Cloud Computing", "Project Management", "Elective I"],
             "attendance": {"Software Engineering": (60, 58), "Web Technologies": (58, 56), "Machine Learning": (62, 60), "Cloud Computing": (59, 57), "Project Management": (30, 29), "Elective I": (45, 43)},
             "marks": {"Software Engineering": (19, 75, 94, "A", 3), "Web Technologies": (20, 78, 98, "A+", 3), "Machine Learning": (18, 72, 90, "A", 3), "Cloud Computing": (19, 76, 95, "A+", 3), "Project Management": (19, 74, 93, "A", 2), "Elective I": (18, 71, 89, "A", 3)}},
            {"student_id": "RVU2021CS006", "user_id": "ananya.desai", "name": "Ananya Desai", "department": "Computer Science", "semester": "6", "email": "ananya.desai@rvu.edu.in", "phone": "+91-9876543215", "enrollment_date": "2021-08-15",
             "subjects": ["Software Engineering", "Web Technologies", "Machine Learning", "Cloud Computing", "Project Management", "Elective I"],
             "attendance": {"Software Engineering": (60, 52), "Web Technologies": (58, 50), "Machine Learning": (62, 55), "Cloud Computing": (59, 51), "Project Management": (30, 26), "Elective I": (45, 40)},
             "marks": {"Software Engineering": (17, 68, 85, "A", 3), "Web Technologies": (18, 70, 88, "A", 3), "Machine Learning": (16, 65, 81, "B+", 3), "Cloud Computing": (18, 72, 90, "A", 3), "Project Management": (17, 68, 85, "A", 2), "Elective I": (18, 69, 87, "A", 3)}},
            # EC Semester 6
            {"student_id": "RVU2021EC001", "user_id": "meera.nair", "name": "Meera Nair", "department": "Electronics", "semester": "6", "email": "meera.nair@rvu.edu.in", "phone": "+91-9876543217", "enrollment_date": "2021-08-15",
             "subjects": ["VLSI Design", "Embedded Systems", "Digital Signal Processing", "Communication Systems", "Project Work", "Elective II"],
             "attendance": {"VLSI Design": (55, 50), "Embedded Systems": (58, 53), "Digital Signal Processing": (60, 56), "Communication Systems": (57, 52), "Project Work": (30, 28), "Elective II": (45, 42)},
             "marks": {"VLSI Design": (18, 72, 90, "A", 4), "Embedded Systems": (19, 75, 94, "A", 4), "Digital Signal Processing": (17, 68, 85, "A", 4), "Communication Systems": (20, 78, 98, "A+", 4), "Project Work": (18, 70, 88, "A", 4), "Elective II": (19, 73, 92, "A", 3)}},
            # ME Semester 6
            {"student_id": "RVU2021ME001", "user_id": "neha.gupta", "name": "Neha Gupta", "department": "Mechanical Engineering", "semester": "6", "email": "neha.gupta@rvu.edu.in", "phone": "+91-9876543221", "enrollment_date": "2021-08-15",
             "subjects": ["Heat Transfer", "Fluid Mechanics", "CAD/CAM", "Machine Design", "Project Work", "Elective III"],
             "attendance": {"Heat Transfer": (58, 53), "Fluid Mechanics": (60, 55), "CAD/CAM": (57, 52), "Machine Design": (59, 54), "Project Work": (30, 28), "Elective III": (45, 42)},
             "marks": {"Heat Transfer": (18, 72, 90, "A", 4), "Fluid Mechanics": (19, 75, 94, "A", 4), "CAD/CAM": (17, 68, 85, "A", 3), "Machine Design": (20, 78, 98, "A+", 4), "Project Work": (18, 70, 88, "A", 4), "Elective III": (19, 73, 92, "A", 3)}},
            # CE Semester 6
            {"student_id": "RVU2021CE001", "user_id": "aman.verma", "name": "Aman Verma", "department": "Civil Engineering", "semester": "6", "email": "aman.verma@rvu.edu.in", "phone": "+91-9876543224", "enrollment_date": "2021-08-15",
             "subjects": ["Geotechnical Engineering", "Transportation Engineering", "Structural Analysis", "Concrete Technology", "Project Work", "Elective IV"],
             "attendance": {"Geotechnical Engineering": (55, 50), "Transportation Engineering": (58, 53), "Structural Analysis": (60, 56), "Concrete Technology": (57, 52), "Project Work": (30, 28), "Elective IV": (45, 42)},
             "marks": {"Geotechnical Engineering": (18, 72, 90, "A", 4), "Transportation Engineering": (19, 75, 94, "A", 4), "Structural Analysis": (17, 68, 85, "A", 4), "Concrete Technology": (20, 78, 98, "A+", 4), "Project Work": (18, 70, 88, "A", 4), "Elective IV": (19, 73, 92, "A", 3)}},
        ]
        
        # Add students for other semesters (simplified)
        other_semesters = [
            {"student_id": "RVU2022CS003", "user_id": "vikram.singh", "name": "Vikram Singh", "department": "Computer Science", "semester": "5", "email": "vikram.singh@rvu.edu.in", "phone": "+91-9876543212", "enrollment_date": "2022-08-20",
             "subjects": ["Data Structures", "Database Management", "Operating Systems", "Computer Networks"],
             "attendance": {"Data Structures": (60, 55), "Database Management": (58, 53), "Operating Systems": (62, 58), "Computer Networks": (59, 56)},
             "marks": {"Data Structures": (18, 72, 90, "A", 4), "Database Management": (19, 75, 94, "A", 4), "Operating Systems": (17, 68, 85, "A", 4), "Computer Networks": (20, 78, 98, "A+", 4)}},
            {"student_id": "RVU2022CS004", "user_id": "priya.sharma", "name": "Priya Sharma", "department": "Computer Science", "semester": "4", "email": "priya.sharma@rvu.edu.in", "phone": "+91-9876543213", "enrollment_date": "2022-08-20",
             "subjects": ["Programming in C", "Data Structures", "Database Management", "Operating Systems"],
             "attendance": {"Programming in C": (55, 50), "Data Structures": (58, 53), "Database Management": (60, 56), "Operating Systems": (57, 52)},
             "marks": {"Programming in C": (18, 72, 90, "A", 3), "Data Structures": (19, 75, 94, "A", 4), "Database Management": (17, 68, 85, "A", 4), "Operating Systems": (20, 78, 98, "A+", 4)}},
        ]
        
        students_data.extend(other_semesters)
        
        for student_data in students_data:
            student = Student(
                student_id=student_data["student_id"],
                user_id=student_data["user_id"],
                name=student_data["name"],
                department=student_data["department"],
                semester=student_data["semester"],
                email=student_data["email"],
                phone=student_data.get("phone"),
                enrollment_date=student_data["enrollment_date"]
            )
            db.add(student)
            db.flush()
            
            # Add attendance
            for subject, (total, attended) in student_data["attendance"].items():
                attendance = Attendance(
                    student_id=student.student_id,
                    subject=subject,
                    total_classes=total,
                    attended=attended
                )
                db.add(attendance)
            
            # Add marks
            for subject, (internal, external, total, grade, credits) in student_data["marks"].items():
                marks = Marks(
                    student_id=student.student_id,
                    semester=student_data["semester"],
                    subject=subject,
                    internal_marks=internal,
                    external_marks=external,
                    total_marks=total,
                    grade=grade,
                    credits=credits
                )
                db.add(marks)
            
            # Add timetable
            days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
            times = ["09:00-10:00", "10:00-11:00", "11:30-12:30", "14:00-15:00"]
            faculties = ["Dr. Anil Kumar", "Dr. Priya Singh", "Dr. Ramesh Patel", "Dr. Sunita Rao"]
            dept_code = student_data["department"][:2].upper() if len(student_data["department"]) >= 2 else "CS"
            
            for i, subject in enumerate(student_data["subjects"][:6]):
                timetable = Timetable(
                    student_id=student.student_id,
                    day=days[i % len(days)],
                    time=times[i % len(times)],
                    subject=subject,
                    faculty=faculties[i % len(faculties)],
                    room=f"{dept_code}-{101 + i}"
                )
                db.add(timetable)
            
            # Add exam schedule
            base_date = datetime(2024, 12, 15)
            for i, subject in enumerate(student_data["subjects"][:4]):
                exam = ExamSchedule(
                    student_id=student.student_id,
                    exam_id=f"EX{100 + i}",
                    subject=subject,
                    date=(base_date.replace(day=15 + i*2)).strftime("%Y-%m-%d"),
                    time="09:00-12:00",
                    venue=f"Hall {chr(65 + (i % 4))}",
                    hall_ticket_required=True
                )
                db.add(exam)
        
        db.commit()
        
        # Create initial events
        events_data = [
            {"event_id": "EVT001", "title": "TechFest 2024", "description": "Annual technical festival featuring coding competitions, hackathons, and tech talks", "category": "fest", "date": "2024-12-20", "time": "09:00-18:00", "venue": "Main Auditorium", "organizer": "Technical Committee", "registration_required": True, "registration_link": "https://rvu.edu.in/techfest/register", "contact": "techfest@rvu.edu.in"},
            {"event_id": "EVT002", "title": "Cultural Night", "description": "Evening of music, dance, and cultural performances by students", "category": "cultural", "date": "2024-12-22", "time": "18:00-22:00", "venue": "Open Air Theatre", "organizer": "Cultural Committee", "registration_required": False, "contact": "cultural@rvu.edu.in"},
            {"event_id": "EVT003", "title": "Sports Day", "description": "Annual sports meet with various competitions and games", "category": "sports", "date": "2024-12-25", "time": "08:00-17:00", "venue": "Sports Complex", "organizer": "Sports Committee", "registration_required": True, "registration_link": "https://rvu.edu.in/sports/register", "contact": "sports@rvu.edu.in"},
        ]
        
        for event_data in events_data:
            event = Event(**event_data)
            db.add(event)
        
        db.commit()
        
    except Exception as e:
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
