rooms = {
    "CS101": "3004",
    "CS102": "4501",
    "CS103": "6755",
    "NT110": "1244",
    "CM241": "1411",
}

instructors = {
    "CS101": "Haynes",
    "CS102": "Alvarado",
    "CS103": "Rich",
    "NT110": "Burke",
    "CM241": "Lee",
}

meeting_times = {
    "CS101": "8:00 a.m.",
    "CS102": "9:00 a.m.",
    "CS103": "10:00 a.m.",
    "NT110": "11:00 a.m.",
    "CM241": "1:00 p.m.",
}

course_number = input("Enter a course number: ").strip().upper()

if course_number in rooms:
    print(f"Room: {rooms[course_number]}")
    print(f"Instructor: {instructors[course_number]}")
    print(f"Meeting time: {meeting_times[course_number]}")
else:
    print("Course not found.")