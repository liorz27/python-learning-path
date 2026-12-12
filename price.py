name = input("Enter student name: ").strip()
lesson_price = 120
lessons_weekly  = int(input("How many lessons per week? ").strip())
print (f"{name}: {lessons_weekly} lessons a week = {lessons_weekly*4} lessons a month = {lessons_weekly*4*lesson_price} ILS total")