from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import connection, IntegrityError

# Welcome Page
def welcome(request):
    return render(request, 'welcome.html')

# Register Old Age Home
def register_oldage_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        address = request.POST.get('address', '').strip()
        contact = request.POST.get('contact', '').strip()
        password = request.POST.get('password', '').strip()

        if not all([name, email, address, contact, password]):
            messages.error(request, "All fields are required.")
            return render(request, 'register_oldage.html')

        try:
            with connection.cursor() as cursor:
                # Duplicate check (case-insensitive)
                cursor.execute("SELECT id FROM silvernest_oldagehome WHERE LOWER(email) = ?", [email])
                if cursor.fetchone():
                    messages.error(request, "Email already registered.")
                    return render(request, 'register_oldage.html')

                # Insert
                cursor.execute("""
                    INSERT INTO silvernest_oldagehome (name, email, address, contact, password)
                    VALUES (?, ?, ?, ?, ?)
                """, [name, email, address, contact, password])

            messages.success(request, "Old Age Home registered successfully!")
            return redirect('welcome')

        except IntegrityError as ie:
            messages.error(request, "Email already exists. Try a different one.")
        except Exception as e:
            import traceback
            print("[OldAge insert failed]", e)
            traceback.print_exc()
            messages.error(request, "Registration failed. Please try again.")

    return render(request, 'register_oldage.html')

# Register Donor
def register_donor_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        contact = request.POST.get('contact', '').strip()
        password = request.POST.get('password', '').strip()

        print("Received:", name, email, contact, password)

        if not all([name, email, contact, password]):
            messages.error(request, "All fields are required.")
            return render(request, 'register_donor.html')

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id FROM silvernest_donor WHERE LOWER(email) = ?", [email])
                if cursor.fetchone():
                    messages.error(request, "Email already registered.")
                    return render(request, 'register_donor.html')

                cursor.execute("""
                    INSERT INTO silvernest_donor (name, email, contact, password)
                    VALUES (?, ?, ?, ?)
                """, [name, email, contact, password])
                print("Insert successful.")

            messages.success(request, "Donor registered successfully!")
            return redirect('welcome')

        except IntegrityError:
            messages.error(request, "Email already exists. Try a different one.")
        except Exception as e:
            import traceback
            print("Insert failed:", e)
            traceback.print_exc()
            messages.error(request, "Registration failed. Please try again.")

    return render(request, 'register_donor.html')

# Donor Login
def login_donor_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '').strip()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id FROM silvernest_donor
                WHERE LOWER(email) = ? AND password = ?
            """, [email, password])
            row = cursor.fetchone()

        if row:
            request.session['donor_id'] = row[0]
            return redirect('dashboard_donor')
        messages.error(request, "Invalid credentials.")
    return render(request, 'login_donor.html')

# Old Age Home Login
def login_oldage_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '').strip()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id FROM silvernest_oldagehome
                WHERE LOWER(email) = ? AND password = ?
            """, [email, password])
            row = cursor.fetchone()

        if row:
            request.session['home_id'] = row[0]
            return redirect('dashboard_oldage')
        messages.error(request, "Invalid credentials.")
    return render(request, 'login_oldage.html')

# Donor Dashboard
def donor_dashboard_view(request):
    if 'donor_id' not in request.session:
        return redirect('login_donor')
    return render(request, 'donor_dashboard.html')

# Old Age Home Dashboard
def oldage_dashboard_view(request):
    if 'home_id' not in request.session:
        return redirect('login_oldage')
    return render(request, 'oldage_dashboard.html')

# Logout
def logout_view(request):
    request.session.flush()
    return redirect('welcome')
