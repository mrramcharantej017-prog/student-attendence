Student Attendance Management System
A Python-based student attendance management project with an admin dashboard. The application stores student and administrator data in JSON files and uses HTML and CSS for its web interface.
Project Structure
SmartAttendanceProject/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── admin.json
│   └── students.json
│
├── static/
│   └── style.css
│
└── templates/
    └── admin_dashboard.html
Features
- Web-based student attendance management.
- Admin dashboard interface.
- Student data stored in data/students.json.
- Administrator data stored in data/admin.json.
- HTML templates in the templates/ directory.
- CSS styling in the static/ directory.
The exact attendance operations and login/authentication features depend on the implementation in app.py.

Tech Stack
- Backend: Python
- Frontend: HTML, CSS
- Data storage: JSON
Requirements
- Python 3.10 or later
- pip
Installation and Setup
1. Clone the repository
git clone <your-repository-url>
2. Open the project directory
cd SmartAttendanceProject
3. Create a virtual environment (recommended)
Windows PowerShell:
python -m venv venv
.\venv\Scripts\Activate.ps1
macOS / Linux:
python3 -m venv venv
source venv/bin/activate
4. Install dependencies
pip install -r requirements.txt
5. Run the application
python app.py
Open the local URL shown in your terminal.
Project Files
File	Description
app.py	Main Python application.
requirements.txt	Python dependencies required by the project.
data/admin.json	Administrator data.
data/students.json	Student data.
static/style.css	Stylesheet for the web interface.
templates/admin_dashboard.html	Admin dashboard page template.
Future Improvements
- Attendance reports with date-wise filtering.
- Export attendance records to CSV or PDF.
- Search and filter student records.
- Database integration for improved data management.
Author
Ramcharan Tej Dumpeti

GitHub: mrramcharantej017-prog
