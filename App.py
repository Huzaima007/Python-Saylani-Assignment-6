# 1. Password Strength Checker

def is_strong(password):
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)

    return len(password) >= 8 and has_upper and has_lower and has_digit


# 2. Delivery Time Estimator

def estimate_delivery(distance_km, speed_kmph):
    return distance_km / speed_kmph


# 3. Mobile Data Usage Calculator

def remaining_data(total_gb, used_gb):
    return total_gb - used_gb


# 4. Total Cost with Discount

def total_cost(tickets, price_per_ticket):
    total = tickets * price_per_ticket

    if tickets > 5:
        total *= 0.9

    return total


# 5. Fuel Efficiency

def fuel_efficiency(km, liters):
    return km / liters


# 6. Extract Username

def extract_username(email):
    return email.split("@")[0]


# 7. Transaction 

def process_transaction(balance, amount, transaction_type):

    if transaction_type == "deposit":
        balance += amount

    elif transaction_type == "withdraw":
        if amount > balance:
            return "Transaction Failed"
        balance -= amount

    elif transaction_type == "transfer":
        fee = amount * 0.01
        total = amount + fee

        if total > balance:
            return "Transaction Failed"

        balance -= total

    return balance


# 8. Assign Priority

def assign_priority(age, emergency_level):

    if age > 60 or emergency_level > 7:
        return "High"

    elif 40 <= age <= 60 or 4 <= emergency_level <= 7:
        return "Medium"

    else:
        return "Low"


# 9. Analyze Results

def analyze_results(marks_list):

    highest = max(marks_list)
    lowest = min(marks_list)
    average = sum(marks_list) / len(marks_list)

    passed = len([m for m in marks_list if m >= 50])
    pass_rate = (passed / len(marks_list)) * 100

    return {
        "Highest": highest,
        "Lowest": lowest,
        "Average": average,
        "Pass Rate": pass_rate
    }


# 10. Airline Seat Booking

def book_seat(seats, seat_requested):

    if seat_requested not in seats:
        return "Invalid Seat"

    if seats[seat_requested] == "booked":
        return "Seat Already Booked"

    seats[seat_requested] = "booked"
    return seats


# 11. Tax Calculator

def calculate_tax(salary):

    if salary <= 50000:
        tax = 0

    elif salary <= 100000:
        tax = salary * 0.05

    elif salary <= 200000:
        tax = salary * 0.12

    else:
        tax = salary * 0.20

    return tax


# 12. Fraud Detection

def is_suspicious(amount, location, hour):

    if amount > 100000:
        return True

    if location != "Pakistan":
        return True

    if hour < 6 or hour > 22:
        return True

    return False


# 13. Ticket Price Calculator

def calculate_ticket_price(age, day):

    if age < 12:
        price = 200

    elif 12 <= age <= 18:
        price = 300

    else:
        price = 500

    if day == "Wednesday":
        price *= 0.8

    print(f"Final Ticket Price: {price} PKR")


# 14. Attendance Percentage

def attendance_percentage(total_classes, attended):

    percentage = (attended / total_classes) * 100

    print(f"Attendance: {percentage}%")

    if percentage < 75:
        print("You are not allowed in exam")
    else:
        print("You can sit in exam")


# 15. Delivery Charge Calculator

def delivery_charge(distance):

    if distance <= 5:
        charge = 0

    elif distance <= 15:
        charge = (distance - 5) * 20

    else:
        charge = (10 * 20) + ((distance - 15) * 30)

    print(f"Delivery Charge: {charge} PKR")


# 16. Count Character

def count_character(text, char):

    count = text.count(char)

    print(f"Character '{char}' appears {count} times.")


# 17. Generate Bill

def generate_bill(items):

    subtotal = 0

    for item in items:
        total = item["price"] * item["qty"]
        subtotal += total

        print(f"{item['name']} — Qty: {item['qty']} — Total: {total}")

    tax = subtotal * 0.08
    service_charge = subtotal * 0.05
    final_bill = subtotal + tax + service_charge

    print(f"Subtotal: {subtotal}")
    print(f"Tax (8%): {tax}")
    print(f"Service Charge (5%): {service_charge}")
    print(f"Final Bill: {final_bill}")

    return final_bill


# 18. Generate Salary Slip

def generate_salary(employee):

    basic = employee["basic"]
    overtime_pay = employee["overtime_hours"] * 300

    performance = employee["performance"]

    if performance == "excellent":
        bonus = basic * 0.20

    elif performance == "good":
        bonus = basic * 0.10

    elif performance == "average":
        bonus = basic * 0.05

    else:
        bonus = 0

    gross = basic + overtime_pay + bonus

    income_tax = gross * 0.12
    medical = 1000

    net_salary = gross - income_tax - medical

    print(f"Employee: {employee['name']}")
    print(f"Basic Salary: {basic}")
    print(f"Overtime Pay: {overtime_pay}")
    print(f"Performance Bonus: {bonus}")
    print(f"Gross Salary: {gross}")
    print(f"Income Tax (12%): {income_tax}")
    print(f"Medical Insurance: {medical}")
    print(f"Net Salary: {net_salary}")


# 19. Patient Bill Calculator

def calculate_patient_bill(patient):

    room_rates = {
        "General": 2000,
        "Semi-Private": 4000,
        "Private": 6000
    }

    room_charges = room_rates[patient["room_type"]] * patient["days_admitted"]
    test_charges = sum(patient["tests"])

    subtotal = room_charges + test_charges

    discount = subtotal * 0.10

    net_bill = subtotal - discount

    print(f"Patient: {patient['name']}")
    print(f"Room Charges: {room_charges}")
    print(f"Test Charges: {test_charges}")
    print(f"Subtotal: {subtotal}")
    print(f"Insurance Discount (10%): {discount}")
    print(f"Net Bill: {net_bill}")


# 20. Course Progress

def course_progress(student):

    completion = (student["lessons_completed"] / student["total_lessons"]) * 100

    avg_quiz = sum(student["quizzes"]) / len(student["quizzes"])

    if completion >= 80:
        status = "On Track"

    elif completion >= 50:
        status = "Needs Improvement"

    else:
        status = "Behind"

    print(f"Student: {student['name']}")
    print(f"Lesson Completion: {completion}%")
    print(f"Average Quiz Score: {avg_quiz}")
    print(f"Progress Status: {status}")


# 21. Task Manager

tasks = []

def add_task(task):
    tasks.append(task)

def remove_task(task):

    if task in tasks:
        tasks.remove(task)
    else:
        print("Task not found")

def show_tasks():
    print("Current Tasks:", tasks)


# 22. Employee Bonus using Lambda

employees = [
    {"name": "Ali", "salary": 50000, "performance": 0.9},
    {"name": "Sara", "salary": 40000, "performance": 0.7},
    {"name": "Omar", "salary": 45000, "performance": 0.5}
]

bonus_calculator = lambda emp: emp["salary"] * emp["performance"]

for emp in employees:
    bonus = bonus_calculator(emp)

    if bonus >= 40000:
        print(f"{emp['name']} — Bonus: {bonus}")


# 23. Sort Students by Average

students = [
    {"name": "Ubaid", "scores": [80, 90, 70]},
    {"name": "Ali", "scores": [60, 75, 65]},
    {"name": "Sara", "scores": [95, 85, 90]}
]

sorted_students = sorted(
    students,
    key=lambda s: sum(s["scores"]) / len(s["scores"]),
    reverse=True
)

for student in sorted_students:
    avg = sum(student["scores"]) / len(student["scores"])
    print(f"{student['name']} — Average: {avg}")


# 24. Filter Hot Temperatures

temperatures = [22, 35, 28, 40, 18, 30]

hot_days = list(filter(lambda t: t > 30, temperatures))

print("Hot Days:", hot_days)


# 25. Top Performing Students

students = [
    {"name": "Ubaid", "average_score": 80},
    {"name": "Ali", "average_score": 90},
    {"name": "Sara", "average_score": 88}
]

top_students = list(filter(lambda s: s["average_score"] >= 85, students))

for student in top_students:
    print(f"{student['name']} — {student['average_score']}")


# 26. Online Store Pricing

def calculate_discount(price, category):

    if category == "Electronics" and price > 1000:
        return price * 0.15

    elif category == "Clothing" and price > 500:
        return price * 0.10

    elif category == "Groceries":
        return price * 0.05

    return 0


def apply_coupon(price, coupon_code):

    def coupon():
        if coupon_code == "SAVE10":
            return 10

        elif coupon_code == "SAVE20" and price > 200:
            return 20

        return 0

    return coupon()


def final_price(price, category, coupon):

    discount = calculate_discount(price, category)

    price_after_discount = price - discount

    coupon_discount = apply_coupon(price_after_discount, coupon)

    price_after_coupon = price_after_discount - coupon_discount

    final = price_after_coupon * 1.08

    print(f"Price after discount: {price_after_discount}")
    print(f"Price after coupon: {price_after_coupon}")
    print(f"Final Price with Tax: {final}")


# 27. Hotel Billing System

def room_charges(nights, room_type):

    rates = {
        "Standard": 100,
        "Deluxe": 200,
        "Suite": 400
    }

    return nights * rates[room_type]


def additional_services(services):

    prices = {
        "Breakfast": 20,
        "Spa": 50,
        "Gym": 10
    }

    return sum(prices[service] for service in services)


def apply_membership_discount(amount, membership_years):

    if membership_years > 5:
        return amount * 0.10

    elif membership_years > 2:
        return amount * 0.05

    return 0


def total_bill(nights, room_type, services, membership_years):

    room_total = room_charges(nights, room_type)

    services_total = additional_services(services)

    subtotal = room_total + services_total

    discount = apply_membership_discount(subtotal, membership_years)

    final = subtotal - discount

    print(f"Room Charges: {room_total}")
    print(f"Additional Services: {services_total}")
    print(f"Membership Discount: {discount}")
    print(f"Total Amount: {final}")


# 28. Student Performance System

def average_score(marks):
    return sum(marks) / len(marks)


def grade(avg):

    if avg >= 90:
        return "A"

    elif avg >= 80:
        return "B"

    elif avg >= 70:
        return "C"

    elif avg >= 60:
        return "D"

    return "F"


def honor_roll(avg, extracurricular):

    return avg >= 85 and extracurricular >= 3


def student_summary(student):

    avg = average_score(student["marks"])

    student_grade = grade(avg)

    honor = "Yes" if honor_roll(avg, student["extracurricular"]) else "No"

    print(f"Name: {student['name']}")
    print(f"Average Score: {avg}")
    print(f"Grade: {student_grade}")
    print(f"Honor Roll: {honor}")


# 29. Layered Discount Store

def base_discount(price):
    return price * 0.05


def category_discount(price, category):

    discounts = {
        "Electronics": 0.10,
        "Clothing": 0.08,
        "Grocery": 0.03
    }

    return price * discounts.get(category, 0)


def coupon_discount(price, coupon):

    if coupon == "SAVE10":
        return 10

    return 0


def final_store_price(price, category, coupon):

    base = base_discount(price)

    price1 = price - base

    category_disc = category_discount(price1, category)

    price2 = price1 - category_disc

    coupon_disc = coupon_discount(price2, coupon)

    price3 = price2 - coupon_disc

    final = price3 * 1.08

    print(f"Price after base discount: {price1}")
    print(f"Price after category discount: {price2}")
    print(f"Price after coupon: {price3}")
    print(f"Final Price: {final}")