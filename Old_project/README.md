# EDGE Project - Mid Term Examination Solutions

A comprehensive Django project implementing solutions for all 7 problems from the Mid Term Examination of the Enhancing Digital Government and Economy (EDGE) Project.

## Project Overview

**Institution:** Mawlana Bhashani Science and Technology University (MBSTU)  
**Department:** Computer Science and Engineering (CSE)  
**Track:** Intermediate (Python Django)  
**Examination:** Mid Term 2025  
**Batch:** B1  
**Total Marks:** 20  
**Duration:** 2 Hours  

## Architecture

This project combines all 7 individual problem solutions into a single unified Django application with:

- **Main Project:** `problem7/` - Contains project settings, URLs, and main home view
- **Individual Apps:** Each problem is implemented as a separate Django app
- **Unified Navigation:** Central home page with navigation to all problem solutions
- **Consistent Styling:** Unified UI/UX across all solutions

## Problem Solutions

### Problem 01: Online Bookstore (`bookstore/`)
**File:** `bookstore/views.py`

Features:
- ISBN validation (13-character numeric strings)
- Book catalog lookup with pricing
- Quantity-based discount calculation (10% for qty > 3)
- Order processing and receipt generation
- Error handling for invalid inputs

**URL:** `/bookstore/`

### Problem 02: Inventory Management System (`inventory/`)
**File:** `inventory/views.py`, `inventory/models.py`

Features:
- SKU-based product tracking
- Stock level monitoring
- Restock alerts and thresholds
- Inventory updates with validation
- Low stock reporting

**URL:** `/inventory/`

### Problem 03: Student Grade Analyzer (`student_analyzer/`)
**File:** `student_analyzer/views.py`, `student_analyzer/models.py`

Features:
- Student score processing
- Grade calculation (A/B/C/D/F system)
- Statistical analysis and reporting
- CSV import functionality
- Sorted grade reports

**URL:** `/student_analyzer/`

### Problem 04: Event Scheduler with Conflict Detection (`event_scheduler/`)
**File:** `event_scheduler/views.py`, `event_scheduler/models.py`

Features:
- Event creation and management
- Time conflict detection
- Calendar scheduling
- Time overlap validation
- Event filtering by hour blocks

**URL:** `/event_scheduler/`

### Problem 05: Log File Analyzer (`log_analyzer/`)
**File:** `log_analyzer/views.py`, `log_analyzer/forms.py`

Features:
- Log file upload and parsing
- Error frequency analysis
- Log level categorization
- Unique error type extraction
- Timestamp processing

**URL:** `/log_analyzer/`

### Problem 06: E-Commerce Coupon Engine (`chatbot/`)
**File:** `chatbot/views.py`

Features:
- Shopping cart management
- Coupon code validation
- Discount calculation
- Shipping fee handling
- Final bill computation

**URL:** `/chatbot/`

### Problem 07: Sensor Data Aggregator (`sensor_monitor/`)
**File:** `sensor_monitor/views.py`

Features:
- Temperature sensor data processing
- Rolling average calculations
- Anomaly detection algorithms
- Multi-sensor monitoring
- Threshold-based alerts

**URL:** `/sensor_monitor/`

## Installation and Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd /Users/rangon/python_projects/problem7_django
   ```

2. **Install Django (if not already installed):**
   ```bash
   pip install django
   ```

3. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

5. **Access the application:**
   Open your browser and navigate to `http://127.0.0.1:8000/`

## Project Structure

```
problem7_django/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── book_catalog.py          # Standalone Python implementation (Problem 01)
├── problem.txt              # Original problem descriptions
├── problem7/                # Main Django project
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL routing
│   ├── views.py             # Main home view
│   ├── wsgi.py
│   ├── asgi.py
│   └── templates/
│       └── problem7/
│           └── home.html    # Main navigation page
├── bookstore/               # Problem 01: Online Bookstore
├── inventory/               # Problem 02: Inventory Management
├── student_analyzer/        # Problem 03: Student Grade Analyzer
├── event_scheduler/         # Problem 04: Event Scheduler
├── log_analyzer/           # Problem 05: Log File Analyzer
├── chatbot/                # Problem 06: E-Commerce Coupon Engine
└── sensor_monitor/         # Problem 07: Sensor Data Aggregator
```

## Key Features

### Unified Navigation
- Central home page with problem overview
- Direct links to each problem solution
- Consistent navigation across all apps
- Problem status indicators

### HTTP Response Integration
All solutions properly return HTTP responses as required:
- HTML templates for user interfaces
- JSON responses for AJAX requests
- Proper error handling and validation
- Form processing and data persistence

### Database Integration
- SQLite database for data persistence
- Django ORM for database operations
- Proper model relationships
- Migration support

### Responsive Design
- Mobile-friendly interfaces
- Consistent styling across applications
- Professional UI/UX design
- Accessible navigation

## Technical Implementation

### Core Technologies
- **Backend:** Django 5.2.4
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with responsive design

### Key Components
- **Models:** Database schema for each problem domain
- **Views:** Business logic and request handling
- **Templates:** User interface and presentation
- **URLs:** Routing and navigation
- **Forms:** Data input and validation

## Usage Examples

1. **Access Main Navigation:**
   Visit `http://127.0.0.1:8000/` to see all available problems

2. **Test Bookstore Orders:**
   Navigate to `/bookstore/` and process sample orders

3. **Manage Inventory:**
   Use `/inventory/` to track stock and restock items

4. **Analyze Student Grades:**
   Visit `/student_analyzer/` to process student data

5. **Schedule Events:**
   Use `/event_scheduler/` to add events and detect conflicts

6. **Analyze Logs:**
   Upload log files at `/log_analyzer/` for analysis

7. **Apply Coupons:**
   Test coupon functionality at `/chatbot/`

8. **Monitor Sensors:**
   Process sensor data at `/sensor_monitor/`

## Testing

Each app includes comprehensive testing functionality:
- Unit tests for core functions
- Integration tests for views
- Form validation testing
- Database operation testing

Run tests with:
```bash
python manage.py test
```

## Development Notes

- All apps are self-contained but integrated
- Consistent coding standards across all solutions
- Proper error handling and validation
- Scalable architecture for future enhancements
- Documentation and comments throughout codebase

## Credits

**Developer:** EDGE Project Team  
**Course:** Python Django Development  
**Institution:** MBSTU CSE Department  
**Academic Year:** 2025
