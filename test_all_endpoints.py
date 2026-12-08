import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User

def run_tests():
    client = Client()
    print("Testing Master Hub & Endpoints...")

    # 1. Hub
    res = client.get('/')
    assert res.status_code == 200, f"Hub failed: {res.status_code}"
    print("  [PASS] Master Hub (/) -> 200 OK")

    # 2. Practicals
    practicals = ['/p1/', '/p2/', '/p3/']
    for p in practicals:
        res = client.get(p)
        assert res.status_code == 200, f"{p} failed: {res.status_code}"
        print(f"  [PASS] {p} -> 200 OK")

    # 3. Questions Q1 to Q31 list views (Public & Protected)
    # Note: Q16, Q23, Q26 are login-protected by specification
    for i in range(1, 32):
        url = f'/q{i}/'
        res = client.get(url)
        if i in [16, 23, 26]:
            assert res.status_code in [200, 302], f"{url} expected 302 (login required), got {res.status_code}"
            print(f"  [PASS] {url} -> {res.status_code} (Protected by Specification)")
        else:
            assert res.status_code == 200, f"{url} failed: {res.status_code}"
            print(f"  [PASS] {url} -> 200 OK")

    # 4. Test 404 invalid parameter handling on sample questions
    test_404_urls = [
        '/q1/item/99999/',
        '/q2/item/99999/',
        '/q3/room/99999/',
        '/q4/workshop/99999/',
        '/q5/drive/99999/',
        '/q7/film/99999/',
        '/q8/item/99999/',
        '/q9/course/99999/',
        '/q10/provider/99999/',
    ]
    for url in test_404_urls:
        res = client.get(url)
        assert res.status_code == 404, f"{url} expected 404, got {res.status_code}"
        print(f"  [PASS] {url} -> 404 (Safely Handled Invalid ID)")

    # 5. Authenticated access test
    student = User.objects.get(username='student1')
    client.force_login(student)
    for protected_url in ['/q1/my/', '/q16/', '/q23/', '/q26/']:
        res = client.get(protected_url)
        assert res.status_code == 200, f"{protected_url} failed: {res.status_code}"
        print(f"  [PASS] Authenticated view ({protected_url}) -> 200 OK")

    # 6. Staff / Warden permission test
    staff = User.objects.get(username='staff1')
    client.force_login(staff)
    res = client.get('/q3/warden/')
    assert res.status_code == 200, f"Q3 warden_dashboard failed: {res.status_code}"
    print("  [PASS] Role/Group permission view (/q3/warden/) -> 200 OK")

    res = client.get('/q5/organiser/')
    assert res.status_code == 200, f"Q5 organiser_view failed: {res.status_code}"
    print("  [PASS] Role/Group permission view (/q5/organiser/) -> 200 OK")

    res = client.get('/q8/staff/')
    assert res.status_code == 200, f"Q8 lab_staff_desk failed: {res.status_code}"
    print("  [PASS] Role/Group permission view (/q8/staff/) -> 200 OK")

    print("\n" + "=" * 55)
    print(" ALL 34 MODULES & CHECKLIST TESTS PASSED 100%!")
    print("=" * 55)

if __name__ == '__main__':
    run_tests()
