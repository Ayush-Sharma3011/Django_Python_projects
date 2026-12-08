"""
Standalone App Runner for INT253 Django Practical Lab.
Allows running any individual question (Q1 - Q31 or Practical 1 - 3) as its own independent web application.

Usage:
    python run_app.py 1               # Runs Question 1 on http://127.0.0.1:8000/
    python run_app.py q03 8005        # Runs Question 3 on port 8005
    python run_app.py p1              # Runs Practical 1 on http://127.0.0.1:8000/
    python run_app.py                 # Interactive choice menu
"""

import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

APP_MAP = {
    # Practicals
    'p1': 'p01_student_info',
    'p01': 'p01_student_info',
    'practical1': 'p01_student_info',
    'p2': 'p02_student_registration',
    'p02': 'p02_student_registration',
    'practical2': 'p02_student_registration',
    'p3': 'p03_student_management',
    'p03': 'p03_student_management',
    'practical3': 'p03_student_management',

    # Questions Q1 - Q31
    '1': 'q01_lost_found', 'q1': 'q01_lost_found', 'q01': 'q01_lost_found',
    '2': 'q02_cafeteria', 'q2': 'q02_cafeteria', 'q02': 'q02_cafeteria',
    '3': 'q03_hostel_room', 'q3': 'q03_hostel_room', 'q03': 'q03_hostel_room',
    '4': 'q04_workshop', 'q4': 'q04_workshop', 'q04': 'q04_workshop',
    '5': 'q05_blood_donation', 'q5': 'q05_blood_donation', 'q05': 'q05_blood_donation',
    '6': 'q06_travel_package', 'q6': 'q06_travel_package', 'q06': 'q06_travel_package',
    '7': 'q07_movie_review', 'q7': 'q07_movie_review', 'q07': 'q07_movie_review',
    '8': 'q08_equipment_desk', 'q8': 'q08_equipment_desk', 'q08': 'q08_equipment_desk',
    '9': 'q09_course_enquiry', 'q9': 'q09_course_enquiry', 'q09': 'q09_course_enquiry',
    '10': 'q10_service_directory', 'q10': 'q10_service_directory',
    '11': 'q11_sports_inventory', 'q11': 'q11_sports_inventory',
    '12': 'q12_charity_tracker', 'q12': 'q12_charity_tracker',
    '13': 'q13_conference_speaker', 'q13': 'q13_conference_speaker',
    '14': 'q14_produce_marketplace', 'q14': 'q14_produce_marketplace',
    '15': 'q15_digital_noticeboard', 'q15': 'q15_digital_noticeboard',
    '16': 'q16_fitness_log', 'q16': 'q16_fitness_log',
    '17': 'q17_art_gallery', 'q17': 'q17_art_gallery',
    '18': 'q18_parking_pass', 'q18': 'q18_parking_pass',
    '19': 'q19_museum_booking', 'q19': 'q19_museum_booking',
    '20': 'q20_research_paper', 'q20': 'q20_research_paper',
    '21': 'q21_classroom_booking', 'q21': 'q21_classroom_booking',
    '22': 'q22_recycling_request', 'q22': 'q22_recycling_request',
    '23': 'q23_language_journal', 'q23': 'q23_language_journal',
    '24': 'q24_community_event', 'q24': 'q24_community_event',
    '25': 'q25_pet_adoption', 'q25': 'q25_pet_adoption',
    '26': 'q26_invoice_register', 'q26': 'q26_invoice_register',
    '27': 'q27_quiz_attempt', 'q27': 'q27_quiz_attempt',
    '28': 'q28_laundry_service', 'q28': 'q28_laundry_service',
    '29': 'q29_mentor_portal', 'q29': 'q29_mentor_portal',
    '30': 'q30_recipe_collection', 'q30': 'q30_recipe_collection',
    '31': 'q31_student_activity', 'q31': 'q31_student_activity',
}

def main():
    target = None
    port = '8000'

    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) >= 1:
        target = args[0].lower().strip()
    if len(args) >= 2:
        port = args[1].strip()

    if not target or target not in APP_MAP:
        print("=" * 70)
        print(" INT253 - Run Any Question / Practical Standalone")
        print("=" * 70)
        print("Usage: python run_app.py <question_number_or_code> [port]")
        print("Examples:")
        print("  python run_app.py 1          -> Runs Q1 Campus Lost-and-Found Portal")
        print("  python run_app.py 2          -> Runs Q2 Cafeteria Menu and Feedback")
        print("  python run_app.py p1         -> Runs Practical 1 Student Info Website")
        print("  python run_app.py 15 8001    -> Runs Q15 Digital Noticeboard on port 8001")
        print("-" * 70)
        print("Available options: 1 to 31 (for Q1-Q31), or p1, p2, p3 (for Practicals)")
        print("=" * 70)
        choice = input("Enter question number to run standalone (or press Enter to exit): ").strip().lower()
        if not choice or choice not in APP_MAP:
            print("Exiting. You can run 'python manage.py runserver' to launch the entire hub!")
            return
        target = choice

    app_folder = APP_MAP[target]
    print(f"\n[+] Preparing standalone runner for '{app_folder}'...")

    # Create dynamic standalone urlconf module
    standalone_urls_file = BASE_DIR / 'myproject' / 'standalone_urls.py'
    with open(standalone_urls_file, 'w', encoding='utf-8') as f:
        f.write(f'''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('apps.{app_folder}.urls')),
]
''')

    os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'

    import django
    django.setup()
    from django.conf import settings
    settings.ROOT_URLCONF = 'myproject.standalone_urls'

    print(f"[+] Launching standalone web server for {app_folder}...")
    print(f"[+] Access in your browser at: http://127.0.0.1:{port}/")
    print(f"[+] Test credentials: student1 / pass123 | staff1 / pass123 | admin / admin123")
    print(f"[+] Press Ctrl+C to stop.\n")

    from django.core.management import execute_from_command_line
    execute_from_command_line(['manage.py', 'runserver', f'127.0.0.1:{port}'])

if __name__ == '__main__':
    main()
