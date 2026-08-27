try:
    score = input('Enter your score: ')
    score = int(score)

    if 100 >= score >= 90:
        grade = "Grade A"
    elif 89 >= score >= 80:
        grade = "Grade B"
    elif 79 >= score >= 70:
        grade = "Grade C"
    elif 70 > score:
        grade = "Grade: Needs Improvement."

    print(f"Your socre is: {grade}")
except ValueError:
    print ("Error: Please enter a valid numerical score!")
    grade = -1
    print ("Your score has been set to -1")


