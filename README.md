# Student Attendance Management System

A Python-based student attendance management project with an admin dashboard. The project keeps student and administrator data in JSON files and uses HTML/CSS templates to present the web interface.

> **Note:** This README is based on the project structure previously shared. Update the feature list and configuration details if your current implementation differs.

## Project Structure

```text
SmartAttendanceProject/
├── app.py
├── requirements.txt
├── data/
│   ├── admin.json
│   └── students.json
├── static/
│   └── style.css
└── templates/
    └── admin_dashboard.html
```

## Features

- Web-based student attendance project.
- Admin dashboard interface.
- Student data stored in `data/students.json`.
- Admin data stored in `data/admin.json`.
- HTML templates for the application pages.
- CSS styling maintained in the `static` directory.

The exact attendance actions and authentication flow depend on the current implementation in `app.py`.

## Tech Stack

- **Backend:** Python
- **Frontend:** HTML and CSS
- **Data storage:** JSON
- **Application entry point:** `app.py`

## Requirements

- Python 3.10 or later
- pip (Python package installer)

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone <your-repository-url>
   ```

2. Move into the project directory:

   ```bash
   cd SmartAttendanceProject
   ```

3. (Optional but recommended) Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open the local address printed in the terminal by the application.

## Data Files

| File | Purpose |
| --- | --- |
| `data/admin.json` | Stores administrator-related data. |
| `data/students.json` | Stores student-related data. |

Keep these files available when running the application. Do not commit real passwords, private student information, or other sensitive data to a public repository.

## Customization

- Update the HTML files in `templates/` to change page layouts.
- Update `static/style.css` to modify the appearance.
- Update `app.py` to change application logic.
- Keep the JSON data structure consistent with the code that reads and writes it.

## Future Improvements

Possible enhancements include:

- Attendance reports with date-wise filtering.
- Exporting attendance records to CSV or PDF.
- Search and filter options for student records.
- Role-based access for administrators and students.
- Database integration for more reliable data storage.

## Author

**Ramcharan Tej Dumpeti**

GitHub: [mrramcharantej017-prog](https://github.com/mrramcharantej017-prog)
