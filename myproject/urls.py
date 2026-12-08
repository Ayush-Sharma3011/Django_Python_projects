"""
URL configuration for INT253 Django Practical Lab.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Master Lab Portal & Auth registration
    path('', include('apps.portal.urls')),

    # Course Practical Assignments (Screenshots 1 & 2)
    path('p1/', include('apps.p01_student_info.urls')),
    path('p2/', include('apps.p02_student_registration.urls')),
    path('p3/', include('apps.p03_student_management.urls')),

    # Practice Problems (Word Document: Q1 to Q31)
    path('q1/', include('apps.q01_lost_found.urls')),
    path('q2/', include('apps.q02_cafeteria.urls')),
    path('q3/', include('apps.q03_hostel_room.urls')),
    path('q4/', include('apps.q04_workshop.urls')),
    path('q5/', include('apps.q05_blood_donation.urls')),
    path('q6/', include('apps.q06_travel_package.urls')),
    path('q7/', include('apps.q07_movie_review.urls')),
    path('q8/', include('apps.q08_equipment_desk.urls')),
    path('q9/', include('apps.q09_course_enquiry.urls')),
    path('q10/', include('apps.q10_service_directory.urls')),
    path('q11/', include('apps.q11_sports_inventory.urls')),
    path('q12/', include('apps.q12_charity_tracker.urls')),
    path('q13/', include('apps.q13_conference_speaker.urls')),
    path('q14/', include('apps.q14_produce_marketplace.urls')),
    path('q15/', include('apps.q15_digital_noticeboard.urls')),
    path('q16/', include('apps.q16_fitness_log.urls')),
    path('q17/', include('apps.q17_art_gallery.urls')),
    path('q18/', include('apps.q18_parking_pass.urls')),
    path('q19/', include('apps.q19_museum_booking.urls')),
    path('q20/', include('apps.q20_research_paper.urls')),
    path('q21/', include('apps.q21_classroom_booking.urls')),
    path('q22/', include('apps.q22_recycling_request.urls')),
    path('q23/', include('apps.q23_language_journal.urls')),
    path('q24/', include('apps.q24_community_event.urls')),
    path('q25/', include('apps.q25_pet_adoption.urls')),
    path('q26/', include('apps.q26_invoice_register.urls')),
    path('q27/', include('apps.q27_quiz_attempt.urls')),
    path('q28/', include('apps.q28_laundry_service.urls')),
    path('q29/', include('apps.q29_mentor_portal.urls')),
    path('q30/', include('apps.q30_recipe_collection.urls')),
    path('q31/', include('apps.q31_student_activity.urls')),

    # Legacy demo app
    path('myapp/', include('myapp.urls')),
]
