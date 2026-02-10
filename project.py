import sqlite3
from datetime import datetime

# Connect Database
conn = sqlite3.connect("hosp.db")
cursor = conn.cursor()

# Create Tables
def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin(
        admin_id INTEGER PRIMARY KEY,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        specialization TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        date TEXT,
        time TEXT
    )
    """)

    conn.commit()

# Create Default Admin
def create_admin():
    cursor.execute("SELECT * FROM admin")
    if not cursor.fetchone():
        cursor.execute("""
        INSERT INTO admin(admin_id, password)
        VALUES(1, '1234')
        """)
        conn.commit()

# Login
def login():
    print("\n=== ADMIN LOGIN ===")
    admin_id = input("Admin ID: ")
    password = input("Password: ")

    cursor.execute("""
    SELECT * FROM admin
    WHERE admin_id=? AND password=?
    """, (admin_id, password))

    if cursor.fetchone():
        print("Login Successful ✅")
        return True
    else:
        print("Login Failed ❌")
        return False

# Add Patient
def add_patient():
    name = input("Name: ")
    age = input("Age: ")
    gender = input("Gender: ")
    phone = input("Phone: ")

    cursor.execute("""
    INSERT INTO patients(name, age, gender, phone)
    VALUES(?,?,?,?)
    """, (name, age, gender, phone))

    conn.commit()
    print("Patient Added ✅")

# View Patients
def view_patients():
    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    if not data:
        print("No Patients ❌")
        return

    print("\n--- Patients List ---")
    for p in data:
        print(f"ID:{p[0]} | {p[1]} | Age:{p[2]} | {p[3]} | {p[4]}")

# Add Doctor
def add_doctor():
    name = input("Doctor Name: ")
    specialization = input("Specialization: ")

    cursor.execute("""
    INSERT INTO doctors(name, specialization)
    VALUES(?,?)
    """, (name, specialization))

    conn.commit()
    print("Doctor Added ✅")

# View Doctors
def view_doctors():
    cursor.execute("SELECT * FROM doctors")
    data = cursor.fetchall()

    if not data:
        print("No Doctors ❌")
        return

    print("\n--- Doctors List ---")
    for d in data:
        print(f"ID:{d[0]} | {d[1]} | {d[2]}")

# Book Appointment
def book_appointment():
    patient_id = input("Patient ID: ")
    doctor_id = input("Doctor ID: ")
    date = input("Date (YYYY-MM-DD): ")
    time = input("Time (HH:MM): ")

    cursor.execute("""
    INSERT INTO appointments(patient_id, doctor_id, date, time)
    VALUES(?,?,?,?)
    """, (patient_id, doctor_id, date, time))

    conn.commit()
    print("Appointment Booked ✅")

# View Appointments
def view_appointments():
    cursor.execute("""
    SELECT a.id, p.name, d.name, a.date, a.time
    FROM appointments a
    JOIN patients p ON a.patient_id = p.id
    JOIN doctors d ON a.doctor_id = d.id
    """)

    data = cursor.fetchall()

    if not data:
        print("No Appointments ❌")
        return

    print("\n--- Appointments ---")
    for a in data:
        print(f"ID:{a[0]} | {a[1]} → {a[2]} | {a[3]} {a[4]}")

# Delete Patient
def delete_patient():
    pid = input("Enter Patient ID: ")

    cursor.execute("DELETE FROM appointments WHERE patient_id=?", (pid,))
    cursor.execute("DELETE FROM patients WHERE id=?", (pid,))

    conn.commit()
    print("Patient Deleted ✅")

# Main Menu
def menu():
    while True:
        print("\n===== HOSPITAL MANAGEMENT =====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Add Doctor")
        print("4. View Doctors")
        print("5. Book Appointment")
        print("6. View Appointments")
        print("7. Delete Patient")
        print("8. Logout")

        choice = input("Choose (1-8): ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            add_doctor()
        elif choice == "4":
            view_doctors()
        elif choice == "5":
            book_appointment()
        elif choice == "6":
            view_appointments()
        elif choice == "7":
            delete_patient()
        elif choice == "8":
            print("Logged Out 👋")
            break
        else:
            print("Invalid Choice ❌")

# Main Program
def main():
    create_tables()
    create_admin()

    print("\n=== WELCOME TO HOSPITAL SYSTEM ===")

    if login():
        menu()

if __name__ == "__main__":
    main()
