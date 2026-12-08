import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User, Group
from datetime import date, timedelta
from decimal import Decimal

def seed():
    print("Starting data seeding...")

    # 1. Users
    admin_user, _ = User.objects.get_or_create(username='admin', defaults={'is_staff': True, 'is_superuser': True, 'email': 'admin@college.edu'})
    admin_user.set_password('admin123')
    admin_user.is_staff = True
    admin_user.is_superuser = True
    admin_user.save()

    staff_user, _ = User.objects.get_or_create(username='staff1', defaults={'is_staff': True, 'email': 'staff1@college.edu'})
    staff_user.set_password('pass123')
    staff_user.is_staff = True
    staff_user.save()

    student_user, _ = User.objects.get_or_create(username='student1', defaults={'email': 'student1@college.edu'})
    student_user.set_password('pass123')
    student_user.save()

    # 2. Groups
    group_names = ['Warden', 'Organiser', 'Staff', 'LabStaff', 'Editor', 'Finance', 'Instructor', 'Coordinator']
    for gname in group_names:
        grp, _ = Group.objects.get_or_create(name=gname)
        grp.user_set.add(staff_user)
        grp.user_set.add(admin_user)

    # 3. P1
    from apps.p01_student_info.models import StudentRecord
    if not StudentRecord.objects.exists():
        StudentRecord.objects.create(roll_no=101, name='Aarav Sharma', email='aarav@uni.edu', course='B.Tech CSE', semester=5, gpa=Decimal('9.20'))
        StudentRecord.objects.create(roll_no=102, name='Diya Patel', email='diya@uni.edu', course='B.Tech IT', semester=3, gpa=Decimal('8.75'))
        StudentRecord.objects.create(roll_no=103, name='Rohan Verma', email='rohan@uni.edu', course='BCA', semester=6, gpa=Decimal('7.40'))
        StudentRecord.objects.create(roll_no=104, name='Ananya Iyer', email='ananya@uni.edu', course='MCA', semester=2, gpa=Decimal('5.80'))

    # 4. P2
    from apps.p02_student_registration.models import RegistrationSubmission
    if not RegistrationSubmission.objects.exists():
        RegistrationSubmission.objects.create(name='Karan Johar', email='karan@domain.com', age=21, course='B.Tech CSE')
        RegistrationSubmission.objects.create(name='Pooja Hegde', email='pooja@domain.com', age=22, course='MCA')

    # 5. P3
    from apps.p03_student_management.models import Department, ManagedStudent
    if not Department.objects.exists():
        d_cse = Department.objects.create(code='CSE', name='Computer Science and Engineering', hod_name='Dr. R. K. Gupta')
        d_it = Department.objects.create(code='IT', name='Information Technology', hod_name='Dr. Sunita Rao')
        d_ece = Department.objects.create(code='ECE', name='Electronics and Communication', hod_name='Dr. V. Nair')
        ManagedStudent.objects.create(department=d_cse, roll_number='1240101', first_name='Siddharth', last_name='Malhotra', email='sid@uni.edu', phone='9876543210', admission_year=2024)
        ManagedStudent.objects.create(department=d_cse, roll_number='1240102', first_name='Kiara', last_name='Advani', email='kiara@uni.edu', phone='9876543211', admission_year=2024)
        ManagedStudent.objects.create(department=d_it, roll_number='1230201', first_name='Varun', last_name='Dhawan', email='varun@uni.edu', phone='9876543212', admission_year=2023)

    # 6. Q1
    from apps.q01_lost_found.models import FoundItem, LostReport
    if not FoundItem.objects.exists():
        f1 = FoundItem.objects.create(title='HP Wireless Mouse', category='Electronics', description='Black HP 2.4GHz optical mouse found near lab 3.', location_found='Block 34 Lab 3', date_found=date.today() - timedelta(days=2))
        f2 = FoundItem.objects.create(title='Titan Analog Watch', category='Accessories', description='Silver metallic strap Titan watch found in cafeteria.', location_found='Central Cafeteria', date_found=date.today() - timedelta(days=1))
        f3 = FoundItem.objects.create(title='Student Identity Card', category='Cards/ID', description='ID card with Roll 12405678.', location_found='Main Gate Security', date_found=date.today())
        LostReport.objects.create(user=student_user, item_name='Blue Dell Laptop Charger', category='Electronics', description='65W Type-C adapter lost in library.', last_seen_location='Central Library 1st Floor', date_lost=date.today() - timedelta(days=3), contact_phone='9876540001')

    # 7. Q2
    from apps.q02_cafeteria.models import MenuItem, Feedback
    if not MenuItem.objects.exists():
        m1 = MenuItem.objects.create(name='Masala Dosa with Sambar', category='Breakfast', price=Decimal('60.00'), description='Crispy fermented crepe with spiced potato filling.')
        m2 = MenuItem.objects.create(name='Veg Thali Special', category='Lunch', price=Decimal('90.00'), description='Complete meal with 2 rotis, rice, dal, paneer sabzi, and raita.')
        m3 = MenuItem.objects.create(name='Cold Coffee with Ice Cream', category='Snacks', price=Decimal('50.00'), description='Chilled blended espresso with chocolate drizzle.')
        m4 = MenuItem.objects.create(name='Paneer Butter Masala Combo', category='Dinner', price=Decimal('120.00'), description='Rich paneer gravy served with 3 butter naans.')
        Feedback.objects.create(user=student_user, menu_item=m1, rating=5, comments='The sambar was warm and authentic!')
        Feedback.objects.create(user=student_user, menu_item=m2, rating=4, comments='Good quality, quick service during lunch rush.')

    # 8. Q3
    from apps.q03_hostel_room.models import RoomType, RoomRequest
    if not RoomType.objects.exists():
        r1 = RoomType.objects.create(name='Single AC Deluxe Room', capacity=1, fee_per_semester=Decimal('45000.00'), description='Private room with air conditioning, attached bath, and balcony.')
        r2 = RoomType.objects.create(name='Double Non-AC Room', capacity=2, fee_per_semester=Decimal('28000.00'), description='Spacious 2-bed room with shared washroom and high-speed LAN.')
        r3 = RoomType.objects.create(name='Triple Sharing Standard', capacity=3, fee_per_semester=Decimal('20000.00'), description='Cost-effective 3-sharing room with individual study tables.')
        RoomRequest.objects.create(student=student_user, room_type=r1, semester='Fall 2026', student_roll='1240101', status='Pending')

    # 9. Q4
    from apps.q04_workshop.models import Workshop, Registration
    if not Workshop.objects.exists():
        w1 = Workshop.objects.create(title='Building Web Apps with Django & REST', speaker='Alex Mercer (Google)', date=date.today() + timedelta(days=5), venue='Auditorium 2', capacity=60, description='Learn model-view-template architecture, ORM, and building robust RESTful APIs.')
        w2 = Workshop.objects.create(title='Generative AI & LLM Prompt Engineering', speaker='Dr. Emily Chen (DeepMind)', date=date.today() + timedelta(days=12), venue='Seminar Hall A', capacity=80, description='Hands-on session with foundation models, agents, and tool use.')
        Registration.objects.create(user=student_user, workshop=w1, phone='9876543210')

    # 10. Q5
    from apps.q05_blood_donation.models import DonationDrive, VolunteerRegistration
    if not DonationDrive.objects.exists():
        d1 = DonationDrive.objects.create(title='Annual Red Cross Campus Blood Drive', location='Student Activity Centre Ground Floor', drive_date=date.today() + timedelta(days=7), blood_group_needed='O+, A+, B+, AB+', contact_phone='9811223344', description='Help save lives! Refreshments and certification will be provided to all donors.')
        VolunteerRegistration.objects.create(user=student_user, drive=d1, blood_group='O+', phone='9876541234', is_first_time=True)

    # 11. Q6
    from apps.q06_travel_package.models import Destination, TravelPackage
    if not Destination.objects.exists():
        dst1 = Destination.objects.create(name='Manali & Solang Valley', country='India', description='Snowy peaks, paragliding, and river rafting in Himachal.')
        dst2 = Destination.objects.create(name='Goa Coastal Breeze', country='India', description='Sun-kissed beaches, water sports, and historical churches.')
        TravelPackage.objects.create(destination=dst1, title='Manali 5D4N Snow Retreat', duration_days=5, price=Decimal('14999.00'), departure_date=date.today() + timedelta(days=20), description='Includes 3-star stay, daily breakfast & dinner, and cab transfers.')
        TravelPackage.objects.create(destination=dst2, title='Goa 4D3N Beach Carnival', duration_days=4, price=Decimal('11500.00'), departure_date=date.today() + timedelta(days=25), description='Resort near Calangute beach with cruise dinner included.')

    # 12. Q7
    from apps.q07_movie_review.models import Film, Review
    if not Film.objects.exists():
        flm1 = Film.objects.create(title='Interstellar', director='Christopher Nolan', release_year=2014, genre='Sci-Fi / Drama', synopsis='A team of explorers travel through a wormhole in space to ensure humanity survival.')
        flm2 = Film.objects.create(title='3 Idiots', director='Rajkumar Hirani', release_year=2009, genre='Comedy / Drama', synopsis='Two friends search for their long-lost companion while recalling their college days.')
        Review.objects.create(film=flm1, user=student_user, rating=5, review_text='Masterpiece in cinematography, emotional depth, and Hans Zimmer soundtrack.')

    # 13. Q8
    from apps.q08_equipment_desk.models import Equipment, BorrowRequest
    if not Equipment.objects.exists():
        eq1 = Equipment.objects.create(name='Sony Alpha a7 III Mirrorless Camera', serial_number='SN-SNY-7890', category='Camera', description='Full-frame 4K video recording kit with 28-70mm lens.')
        eq2 = Equipment.objects.create(name='Rode Wireless GO II Microphone', serial_number='SN-ROD-4412', category='Audio', description='Dual-channel wireless mic system with lavaliers.')
        Equipment.objects.create(name='Epson Full HD Projector', serial_number='SN-EPS-9901', category='Display', description='3200 lumens portable projector for presentations.')
        BorrowRequest.objects.create(user=student_user, equipment=eq1, borrow_date=date.today(), return_date=date.today() + timedelta(days=2), purpose='Film society documentary shoot.')

    # 14. Q9
    from apps.q09_course_enquiry.models import Course, CourseEnquiry
    if not Course.objects.exists():
        c1 = Course.objects.create(code='CS-301', title='Full Stack Web Development with Django', instructor='Prof. David Miller', duration_weeks=10, fee=Decimal('5000.00'), description='Master backend engineering, relational databases, security, and deployment.')
        c2 = Course.objects.create(code='AI-401', title='Applied Machine Learning with PyTorch', instructor='Dr. Nina Simone', duration_weeks=12, fee=Decimal('7500.00'), description='Deep learning architectures, neural networks, and computer vision models.')
        CourseEnquiry.objects.create(course=c1, name='Rahul Khanna', email='rahul@mail.com', phone='9876500112', message='Does this course include internship placement assistance?')

    # 15. Q10
    from apps.q10_service_directory.models import ServiceProvider, ServiceAppointment
    if not ServiceProvider.objects.exists():
        sp1 = ServiceProvider.objects.create(name='Ramesh Electricals', service_type='Electrician', phone='9812345678', email='ramesh@electric.com', address='Shop 12, Campus Market', hourly_rate=Decimal('250.00'))
        sp2 = ServiceProvider.objects.create(name='QuickFix Plumbing Works', service_type='Plumbing', phone='9812345679', email='quickfix@plumb.com', address='Near Hostel Gate 4', hourly_rate=Decimal('300.00'))
        ServiceAppointment.objects.create(user=student_user, provider=sp1, appointment_date=date.today() + timedelta(days=1), time_slot='02:30 PM - 04:30 PM', problem_notes='Room ceiling fan regulator repair needed.')

    # 16. Q11
    from apps.q11_sports_inventory.models import SportsEquipment, MaintenanceCheck
    if not SportsEquipment.objects.exists():
        se1 = SportsEquipment.objects.create(name='Yonex Astrox Badminton Racket', sport='Badminton', quantity_total=20, quantity_available=16, condition='Good')
        SportsEquipment.objects.create(name='Spalding Basketball Pro Match', sport='Basketball', quantity_total=15, quantity_available=12, condition='Excellent')
        MaintenanceCheck.objects.create(equipment=se1, check_date=date.today() - timedelta(days=5), performed_by='Coach Sharma', notes='Grip replaced and string tension inspected.', status='Operational')

    # 17. Q12
    from apps.q12_charity_tracker.models import Campaign, Pledge
    if not Campaign.objects.exists():
        cp1 = Campaign.objects.create(title='Winter Warmth Blanket Drive', goal_amount=Decimal('50000.00'), raised_amount=Decimal('21500.00'), description='Distributing thick blankets to unhoused community members during extreme cold.', end_date=date.today() + timedelta(days=15), coordinator=staff_user)
        Pledge.objects.create(user=student_user, campaign=cp1, amount=Decimal('1000.00'), message='Happy to support this vital winter initiative.')

    # 18. Q13
    from apps.q13_conference_speaker.models import Speaker, SessionProposal
    if not Speaker.objects.exists():
        spk1 = Speaker.objects.create(name='Dr. Aris Thorne', organization='MIT Media Lab', topic_expertise='Human-AI Interaction', bio='Pioneering research in adaptive agent interfaces.', email='thorne@mit.edu')
        SessionProposal.objects.create(submitter=student_user, speaker=spk1, title='Designing Trustworthy Autonomous Agents', topic='AI Ethics & UI', abstract='An empirical study on human trust patterns when collaborating with multimodal assistants.')

    # 19. Q14
    from apps.q14_produce_marketplace.models import ProduceCategory, Produce, BuyerEnquiry
    if not ProduceCategory.objects.exists():
        pcat1 = ProduceCategory.objects.create(name='Organic Vegetables')
        pcat2 = ProduceCategory.objects.create(name='Fresh Orchard Fruits')
        p1 = Produce.objects.create(category=pcat1, name='Farm Fresh Tomatoes', farmer_name='Harnek Singh', price_per_unit=Decimal('35.00'), stock_quantity=100, unit='kg')
        Produce.objects.create(category=pcat2, name='Kinnow Mandarins', farmer_name='Gurpreet Kaur', price_per_unit=Decimal('50.00'), stock_quantity=200, unit='kg')
        BuyerEnquiry.objects.create(buyer=student_user, produce=p1, quantity=5, contact_number='9876509988', message='Please deliver to Hostel 2 reception.')

    # 20. Q15
    from apps.q15_digital_noticeboard.models import NoticeCategory, Notice
    if not NoticeCategory.objects.exists():
        ncat1 = NoticeCategory.objects.create(name='Academic', badge_color='primary')
        ncat2 = NoticeCategory.objects.create(name='Examination', badge_color='danger')
        Notice.objects.create(category=ncat2, title='Mid-Term Practical Schedule Released', content='Students can check their lab batch timings on the university portal.', posted_by=staff_user, is_urgent=True)
        Notice.objects.create(category=ncat1, title='Library Weekend Extension', content='The central reading hall will remain open until midnight throughout the exam week.', posted_by=staff_user, is_urgent=False)

    # 21. Q16
    from apps.q16_fitness_log.models import WorkoutEntry
    if not WorkoutEntry.objects.exists():
        WorkoutEntry.objects.create(user=student_user, activity='Running', duration_minutes=35, calories_burned=320, workout_date=date.today() - timedelta(days=1), notes='Morning lap around campus sports ground.')
        WorkoutEntry.objects.create(user=student_user, activity='Gym/Weights', duration_minutes=45, calories_burned=280, workout_date=date.today(), notes='Upper body strength workout.')

    # 22. Q17
    from apps.q17_art_gallery.models import ArtistProfile, Artwork
    if not ArtistProfile.objects.exists():
        ap1 = ArtistProfile.objects.create(name='Meera Sanyal', bio='Contemporary impressionist specializing in urban landscapes.')
        Artwork.objects.create(artist=ap1, submitted_by=student_user, title='Monsoon Over Banaras', medium='Oil on Canvas', year=2024, price=Decimal('18000.00'), description='Vivid depiction of rain reflecting upon the ancient stone ghats.', is_approved=True)

    # 23. Q18
    from apps.q18_parking_pass.models import ParkingZone, ParkingPassRequest
    if not ParkingZone.objects.exists():
        pz1 = ParkingZone.objects.create(zone_code='P-NORTH', location_name='North Academic Gate Lot', total_slots=60, available_slots=45, fee_per_month=Decimal('400.00'))
        ParkingPassRequest.objects.create(employee=student_user, zone=pz1, vehicle_number='PB-10-AB-4567', vehicle_type='2-Wheeler Bike', duration_months=6, status='Approved')

    # 24. Q19
    from apps.q19_museum_booking.models import Exhibition, VisitBooking
    if not Exhibition.objects.exists():
        ex1 = Exhibition.objects.create(title='Indus Valley Artifacts & Seals', curator='Dr. K. S. Lal', start_date=date.today() - timedelta(days=10), end_date=date.today() + timedelta(days=40), ticket_price=Decimal('80.00'), description='Rare terracotta figurines, seals, and beadwork from Harappan excavations.')
        VisitBooking.objects.create(user=student_user, exhibition=ex1, visit_date=date.today() + timedelta(days=3), tickets_count=2, total_amount=Decimal('160.00'))

    # 25. Q20
    from apps.q20_research_paper.models import ResearcherProfile, Paper
    if not ResearcherProfile.objects.exists():
        rp1 = ResearcherProfile.objects.create(user=staff_user, department='Computer Science', designation='Associate Professor', research_interests='Distributed Systems, Cloud Security')
        Paper.objects.create(researcher=rp1, title='Fault-Tolerant Consensus Protocols in Edge Networks', journal_name='IEEE Transactions on Cloud Computing', publication_year=2024, doi_or_url='https://doi.org/10.1109/TCC.2024.1234567', abstract='A novel low-latency Byzantine agreement scheme designed for intermittent wireless backhaul.')

    # 26. Q21
    from apps.q21_classroom_booking.models import Classroom, RoomBooking
    if not Classroom.objects.exists():
        cr1 = Classroom.objects.create(room_number='34-201', building='Block 34', seating_capacity=50, has_projector=True)
        Classroom.objects.create(room_number='34-202', building='Block 34', seating_capacity=30, has_projector=False)
        RoomBooking.objects.create(user=student_user, classroom=cr1, booking_date=date.today() + timedelta(days=2), start_time='04:00 PM', end_time='06:00 PM', purpose='INT253 Django Lab Peer Study Group', status='Approved')

    # 27. Q22
    from apps.q22_recycling_request.models import CollectionSchedule, PickupRequest
    if not CollectionSchedule.objects.exists():
        cs1 = CollectionSchedule.objects.create(area_name='Hostel Sector West', collection_day='Every Wednesday', waste_type='Cardboard, Paper & E-waste', instructions='Leave segregated materials outside block door before 9 AM.')
        PickupRequest.objects.create(resident=student_user, schedule=cs1, pickup_address='Hostel 3, Room 214', approximate_weight_kg=12, requested_date=date.today() + timedelta(days=4))

    # 28. Q23
    from apps.q23_language_journal.models import VocabularyEntry
    if not VocabularyEntry.objects.exists():
        VocabularyEntry.objects.create(user=student_user, word='Ubiquitous', part_of_speech='Adjective', level='Advanced', meaning='Present, appearing, or found everywhere.', example_sentence='Smartphones have become ubiquitous in modern academic environments.')
        VocabularyEntry.objects.create(user=student_user, word='Pragmatic', part_of_speech='Adjective', level='Intermediate', meaning='Dealing with things sensibly and realistically in a practical way.', example_sentence='She took a pragmatic approach to modular software architecture.')
        VocabularyEntry.objects.create(user=student_user, word='Resilient', part_of_speech='Adjective', level='Beginner', meaning='Able to recover quickly from difficult conditions.', example_sentence='The distributed service remained resilient despite server restarts.')

    # 29. Q24
    from apps.q24_community_event.models import CommunityEvent, VolunteerSignup
    if not CommunityEvent.objects.exists():
        ce1 = CommunityEvent.objects.create(title='Campus Green Tree Plantation Drive', event_date=date.today() + timedelta(days=10), location='Botanical Gardens & Lake Promenade', required_volunteers=30, description='Planting 500 indigenous saplings across campus grounds.')
        VolunteerSignup.objects.create(user=student_user, event=ce1, preferred_task='Sapling Distribution', phone_number='9876543210')

    # 30. Q25
    from apps.q25_pet_adoption.models import Animal, AdoptionEnquiry
    if not Animal.objects.exists():
        an1 = Animal.objects.create(name='Bruno', species='Dog', breed='Golden Retriever', age_years=2, gender='Male', description='Friendly, well-trained and loves swimming.', is_adopted=False)
        Animal.objects.create(name='Milo', species='Cat', breed='Domestic Shorthair', age_years=1, gender='Female', description='Gentle indoor lap cat, vaccinated and neutered.', is_adopted=False)
        AdoptionEnquiry.objects.create(user=student_user, animal=an1, applicant_name='Aditya Roy', phone='9876511223', housing_type='Independent House with Yard', message='We have a large garden and previous experience with labradors.')

    # 31. Q26
    from apps.q26_invoice_register.models import Customer, Invoice, Payment
    if not Customer.objects.exists():
        cust1 = Customer.objects.create(name='Sunil Singhania', company_name='Apex IT Solutions', email='accounts@apex.io', phone='9811223344', billing_address='Cyber City Tower 4')
        inv1 = Invoice.objects.create(customer=cust1, invoice_number='INV-2026-001', issue_date=date.today() - timedelta(days=10), due_date=date.today() + timedelta(days=20), total_amount=Decimal('45000.00'), is_paid=False)
        Payment.objects.create(invoice=inv1, payment_amount=Decimal('20000.00'), payment_date=date.today() - timedelta(days=2), payment_method='Bank Transfer', notes='Advance partial payment.')

    # 32. Q27
    from apps.q27_quiz_attempt.models import Quiz, QuizAttempt
    if not Quiz.objects.exists():
        qz1 = Quiz.objects.create(title='Django ORM & QuerySets Fundamentals', subject='Python Web Development', total_questions=10, passing_score=7)
        Quiz.objects.create(title='DTL & Template Inheritance Quiz', subject='Django Frontend', total_questions=10, passing_score=6)
        QuizAttempt.objects.create(user=student_user, quiz=qz1, score=9, passed=True)

    # 33. Q28
    from apps.q28_laundry_service.models import LaundryService, LaundryOrder
    if not LaundryService.objects.exists():
        ls1 = LaundryService.objects.create(service_name='Wash & Fold Standard', price_per_kg=Decimal('40.00'), turnaround_hours=24, description='Everyday casual clothes machine wash, tumble dry and fold.')
        LaundryService.objects.create(service_name='Steam Press Express', price_per_kg=Decimal('65.00'), turnaround_hours=12, description='Crisp crease iron and hanging packaging for formals.')
        LaundryOrder.objects.create(user=student_user, service=ls1, weight_kg=Decimal('4.5'), pickup_address='Hostel 4, Room 108', status='In Wash')

    # 34. Q29
    from apps.q29_mentor_portal.models import MentorProfile, MentorAppointment
    if not MentorProfile.objects.exists():
        mp1 = MentorProfile.objects.create(user=staff_user, department='School of Computer Science', expertise='Software Engineering, Cloud Architectures & Career Guidance', office_hours='Tuesdays & Thursdays, 3:00 - 5:00 PM')
        MentorAppointment.objects.create(student=student_user, mentor=mp1, appointment_date=date.today() + timedelta(days=3), time_slot='03:30 PM', agenda='Guidance on final year capstone project tech stack.')

    # 35. Q30
    from apps.q30_recipe_collection.models import RecipeCategory, Recipe
    if not RecipeCategory.objects.exists():
        rcat1 = RecipeCategory.objects.create(name='Quick Desserts')
        rcat2 = RecipeCategory.objects.create(name='Healthy Breakfasts')
        Recipe.objects.create(author=student_user, category=rcat1, title='5-Minute Mug Chocolate Lava Cake', prep_time_minutes=5, ingredients='Flour (3 tbsp), Sugar (2 tbsp), Cocoa powder (1 tbsp), Milk (3 tbsp), Melted butter (1 tbsp), Chocolate piece.', instructions='1. Whisk dry ingredients in a coffee mug.\n2. Add milk and melted butter; mix until smooth.\n3. Drop chocolate piece in center.\n4. Microwave for 65 seconds and serve warm.')

    # 36. Q31
    from apps.q31_student_activity.models import Club, Activity, ActivityRegistration
    if not Club.objects.exists():
        clb1 = Club.objects.create(name='Open Source Developers Club', description='Student community focused on open-source contributions, hackathons, and Linux.', coordinator_name='Aryan Kapoor', email='osdc@college.edu')
        act1 = Activity.objects.create(club=clb1, title='Django 48-Hour Hackathon 2026', activity_date=date.today() + timedelta(days=14), venue='Innovation Hub Hall B', max_participants=100, description='Build and deploy impactful web apps with Django, SQLite and Tailwind.')
        ActivityRegistration.objects.create(user=student_user, activity=act1, status='Confirmed')

    print("Data seeding completed successfully! All 34 apps pre-populated with realistic records.")

if __name__ == '__main__':
    seed()
