schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

hari_sibuk = ""
max_courses = -1

for day, courses in schedule.items():
    if len(courses) > max_courses:
        max_courses = len(courses)
        hari_sibuk = day

print(f"Busiest day: {hari_sibuk} ({max_courses} courses)")

target_course = input("Tuliskan mata kuliah: ")
total_hari = 0

for courses in schedule.values():
    if target_course in courses:
        total_hari += 1

print(f"{target_course}: {total_hari} days")