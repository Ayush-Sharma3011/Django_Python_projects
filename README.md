# INT253 – Django Practical Practice Problems & Practical Assignments

A comprehensive, production-ready Django laboratory implementation fulfilling:
1. **All 31 Practice Problems (Q1 – Q31)** from `INT253_Practical_Practice_Problems.docx`.
2. **All 3 Practical Assignments** from course assignment sheets (Screenshot 1 & Screenshot 2).
3. **Master Interactive Laboratory Hub** (`apps/portal/`) connecting all 34 modules with search, filtering, and quick navigation.
4. **Standalone App Runner (`run_app.py`)** allowing any individual question or practical to run completely independently on its own root `/`.

---

## 🚀 Quick Start Guide

### 1. Activate Environment
The virtual environment is pre-configured in the `venv` directory:
```powershell
# In PowerShell:
.\venv\Scripts\Activate.ps1
```

### 2. Run the Entire Unified Hub (All 34 Modules)
```powershell
python manage.py runserver
```
Visit **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** in your browser.

---

## 🎯 Running Questions Completely Separately (Standalone Mode)

You can launch **any individual problem or practical** as its own isolated web application using `run_app.py`. The chosen app is dynamically mounted at root (`/`):

```powershell
# Run Question 1 (Campus Lost-and-Found Portal) standalone:
python run_app.py 1

# Run Question 2 (Cafeteria Menu & Feedback) standalone on custom port 8005:
python run_app.py 2 8005

# Run Practical 1 (Student Information Website) standalone:
python run_app.py p1

# Run Question 15 (Digital Noticeboard) standalone:
python run_app.py 15
```

---

## 👥 Pre-Configured Test Accounts & Roles

The SQLite database (`db.sqlite3`) is pre-populated with test accounts and role groups:

| Role | Username | Password | Assigned Groups / Access |
|---|---|---|---|
| **Superuser / Admin** | `admin` | `admin123` | Full Django Admin & system-wide superuser |
| **Staff / Warden / Coordinator** | `staff1` | `pass123` | `Warden`, `Organiser`, `Staff`, `LabStaff`, `Editor`, `Finance`, `Instructor`, `Coordinator` |
| **Student / Resident / Member** | `student1` | `pass123` | Regular authenticated user for student submissions & history |

> **Quick Login:** The `/accounts/login/` page includes 1-click credential fill buttons for fast evaluation and grading!

---

## 📋 Complete Practical Exam Checklist Coverage

| Checklist Item | Implementation Details & Proof | Example Modules |
|---|---|---|
| **Project & App Structure** | 34 modular Django apps under `apps/`, configured in `INSTALLED_APPS` and `myproject/urls.py` | All apps (`apps/q01` ... `apps/q31`) |
| **Migrations & Database** | Full SQLite models with primary keys, ForeignKeys, unique constraints, and applied migrations | All apps |
| **URL Parameters & 404 Handling** | Safe lookup using `get_object_or_404()` with custom 404 page for missing or invalid IDs | `/q1/item/99999/`, `/q2/item/99999/`, etc. |
| **DTL Templates & Inheritance** | Shared `templates/base.html` with Bootstrap 5 navbar, footer, messages, `{% for %}`, `{% if %}`, `{% empty %}` | All apps |
| **Forms, CSRF & POST-Redirect-GET** | Django `ModelForm` with CSRF tokens (`{% csrf_token %}`), field validation, flash messages, and redirect after saving | `/q1/new/`, `/q2/feedback/new/`, `/p2/`, etc. |
| **User Authentication** | Login, Logout, User Registration, and `@login_required` view decorators | `/accounts/login/`, `/accounts/register/` |
| **Strict Ownership Checks** | Users can view, edit, or delete only their own records | Q2 (Feedback), Q7 (Reviews), Q10 (Appointments), Q16 (Workouts), Q22 (Pickups), Q23 (Vocab) |
| **Role Groups & Permissions** | Group-based authorization (`Warden`, `Staff`, `Organiser`, `LabStaff`, `Editor`, `Finance`) | Q3 (Warden Desk), Q5 (Organiser), Q8 (Lab Staff), Q17 (Editor), Q26 (Finance) |
| **Sessions & Cookies** | Storing filter choices, temporary confirmations, and learning mode preferences | Q1 (Category cookie/session), Q4 (Workshop session), Q9 (Course cookie), Q14 (Session), Q19 (Temp booking session), Q23 (Level cookie), Q30 (Session), Q31 (Cookie) |
| **Django Admin Customization** | Customized `ModelAdmin` classes with `list_display`, `list_filter`, and `search_fields` | `/admin/` |

---

## 🗂️ App Directory & Problem Mapping

### Course Practical Assignments (Screenshots 1 & 2)
- **`apps/p01_student_info`** (`/p1/`): **Practical 1: Student Information Website** (Home, About, Student directory by `roll_no`, DTL loops & if-else, 404 handling).
- **`apps/p02_student_registration`** (`/p2/`): **Practical 2: Student Registration Form** (Validated form with Name, Email, Age, Course, CSRF, POST-Redirect-GET).
- **`apps/p03_student_management`** (`/p3/`): **Practical 3: Student Management System** (`Department` & `ManagedStudent` models, ForeignKey, ORM CRUD, Admin, user permissions).

### Word Document Practical Practice Problems (Q1 – Q31)
1. **`apps/q01_lost_found`** (`/q1/`): Campus Lost-and-Found Portal (`FoundItem`, `LostReport`, cookie/session category preference).
2. **`apps/q02_cafeteria`** (`/q2/`): Cafeteria Menu and Feedback (`MenuItem`, `Feedback`, ownership check on reviews).
3. **`apps/q03_hostel_room`** (`/q3/`): Hostel Room Request System (`RoomType`, `RoomRequest`, Warden group review workflow).
4. **`apps/q04_workshop`** (`/q4/`): Workshop Registration Portal (`Workshop`, `Registration`, session retains confirmation state).
5. **`apps/q05_blood_donation`** (`/q5/`): Blood Donation Drive (`DonationDrive`, `VolunteerRegistration`, Organiser group roster).
6. **`apps/q06_travel_package`** (`/q6/`): Travel Package Catalogue (`Destination`, `TravelPackage`, staff-only package entry).
7. **`apps/q07_movie_review`** (`/q7/`): Movie Review Website (`Film`, `Review`, user ownership check on critiques).
8. **`apps/q08_equipment_desk`** (`/q8/`): Equipment Borrowing Desk (`Equipment`, `BorrowRequest`, Lab Staff approval desk).
9. **`apps/q09_course_enquiry`** (`/q9/`): Online Course Enquiry (`Course`, `CourseEnquiry`, staff enquiry inbox, cookie preference).
10. **`apps/q10_service_directory`** (`/q10/`): Local Service Directory (`ServiceProvider`, `ServiceAppointment`, strict appointment privacy).
11. **`apps/q11_sports_inventory`** (`/q11/`): Sports Equipment Inventory (`SportsEquipment`, `MaintenanceCheck`, sports staff logs).
12. **`apps/q12_charity_tracker`** (`/q12/`): Charity Donation Tracker (`Campaign`, `Pledge`, coordinator campaign permissions).
13. **`apps/q13_conference_speaker`** (`/q13/`): Conference Speaker Directory (`Speaker`, `SessionProposal`, organiser review panel).
14. **`apps/q14_produce_marketplace`** (`/q14/`): Farm Produce Marketplace (`ProduceCategory`, `Produce`, `BuyerEnquiry`, session category memory).
15. **`apps/q15_digital_noticeboard`** (`/q15/`): Digital Noticeboard (`NoticeCategory`, `Notice`, staff publishing permission).
16. **`apps/q16_fitness_log`** (`/q16/`): Personal Fitness Log (`WorkoutEntry`, strict user exercise log ownership).
17. **`apps/q17_art_gallery`** (`/q17/`): Art Gallery Catalogue (`ArtistProfile`, `Artwork`, Editor group approval panel).
18. **`apps/q18_parking_pass`** (`/q18/`): Vehicle Parking Pass (`ParkingZone`, `ParkingPassRequest`, security staff approval).
19. **`apps/q19_museum_booking`** (`/q19/`): Museum Visit Booking (`Exhibition`, `VisitBooking`, temporary session booking state).
20. **`apps/q20_research_paper`** (`/q20/`): Research Paper Repository (`ResearcherProfile`, `Paper`, Researcher group permission).
21. **`apps/q21_classroom_booking`** (`/q21/`): Classroom Resource Booking (`Classroom`, `RoomBooking`, study group requests, staff management).
22. **`apps/q22_recycling_request`** (`/q22/`): Recycling Collection Requests (`CollectionSchedule`, `PickupRequest`, resident privacy).
23. **`apps/q23_language_journal`** (`/q23/`): Language Learning Journal (`VocabularyEntry`, learning level preference cookie).
24. **`apps/q24_community_event`** (`/q24/`): Community Event Volunteer Roster (`CommunityEvent`, `VolunteerSignup`, coordinator master roster).
25. **`apps/q25_pet_adoption`** (`/q25/`): Pet Adoption Listings (`Animal`, `AdoptionEnquiry`, shelter staff animal updates).
26. **`apps/q26_invoice_register`** (`/q26/`): Small Business Invoice Register (`Customer`, `Invoice`, `Payment`, finance staff permissions).
27. **`apps/q27_quiz_attempt`** (`/q27/`): Online Quiz Attempt Register (`Quiz`, `QuizAttempt`, learner privacy & instructor review).
28. **`apps/q28_laundry_service`** (`/q28/`): Laundry Service Order Portal (`LaundryService`, `LaundryOrder`, staff status updates).
29. **`apps/q29_mentor_portal`** (`/q29/`): Mentor Appointment Portal (`MentorProfile`, `MentorAppointment`, student-mentor scheduling).
30. **`apps/q30_recipe_collection`** (`/q30/`): Digital Recipe Collection (`RecipeCategory`, `Recipe`, session category filter).
31. **`apps/q31_student_activity`** (`/q31/`): Integrated Student Activity Portal (`Club`, `Activity`, `ActivityRegistration`, club coordinator panel).

---

## 🧪 Automated Test Suite

To verify all 34 modules, URL routes, 404 handlers, authentication, and permissions:
```powershell
python test_all_endpoints.py
```
Output:
```
=======================================================
 ALL 34 MODULES & CHECKLIST TESTS PASSED 100%!
=======================================================
```
