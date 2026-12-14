"""students = [
    {
        "name": "Alex",
        "subjects": {
            "Python": 85,
            "Math": 90,
            "Physics": 78
        }
    },
    {
        "name": "Sam",
        "subjects": {
            "Python": 92,
            "Math": 81,
            "Physics": 88
        }
    },
    {
        "name": "John",
        "subjects": {
            "Python": 35,
            "Math": 72,
            "Physics": 65
        }
    },
    {
        "name": "Emma",
        "subjects": {
            "Python": 78,
            "Math": 95,
            "Physics": 91
        }
    }
]
Your function should:
1. Calculate the average marks for each subject across all students.
2. Identify the subject with the lowest average.
3. Return a dictionary containing the subject and its average.
"""

def lowest_average_subject(student_details):
    totals_subject = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    #Getting the Subject Totals
    for student in student_details:
        for subject, marks in student["subjects"].items():
            totals_subject[subject] += marks

    #Figuring out the average
    averages_subject = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    for subject in totals_subject:
        averages_subject[subject] = totals_subject[subject] / len(student_details)

    #Returning a dictionary with the lowest averaged student
    lowest_average = averages_subject["Python"]
    lowest_avg_student = {}
    for subject, marks in averages_subject.items():
        if lowest_average > marks:
            lowest_average = float("inf")
            lowest_avg_student[subject] = marks
    return lowest_avg_student








        