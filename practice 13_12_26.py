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
Write a function called student_averages(student_data) that:
1. Iterates through every student.
2. Calculates the average marks across their three subjects.
3. Creates a dictionary where:
   - Each student's name is the key.
   - Their average marks are the value.
4. Returns that dictionary."""

def student_averages(student_data):
    averages = {}
    for student in student_data:
        marks_sum = 0
        for subjects in student["subjects"].values():
            marks_sum = marks_sum + subjects
        student_average = marks_sum / 3
        averages[student["name"]] = student_average
    return averages

students = [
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
result = student_averages(student_data = students)
print (result)


"""
students = [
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
Requirements:
1. Go through every student.
2. Identify the highest-scoring student in each subject.
3. Return a dictionary containing the subject as the key and the student's name as the value."""

def subject_toppers(student_details):
    toppers = {
        "Python": {"marks": 0, 
                   "name": ""},
        "Math": {"marks": 0,
                 "name": ""},
        "Physics": {"marks": 0,
                    "name": ""},
    }
    for student in student_details:
        for subject, marks in student["subjects"].items():
            if marks > toppers[subject]["marks"]:
                toppers[subject]["name"] = student["name"]
                toppers[subject]["marks"] = marks
    return toppers

students = [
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
result = subject_toppers(student_details = students)
print (result)





"""
students = [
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
Find students who failed at least one subject.
Return a list of student names who scored below 40 in at least one subject.
"""

def find_failed_students(student_details):
    failed_students = []
    for student in student_details:
        for marks in student["subjects"].values():
            if marks < 40:
                failed_students.append(student["name"])
    final_list = set(failed_students)
    return final_list

students = [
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

result = find_failed_students(student_details = students)
print (result)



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
2. Identify the subject with the highest average.
3. Return the subject name and its average.
"""

def highest_avg_subject(student_details):
    subject_totals = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    for student in student_details:
        for subject, marks in student["subjects"].items():
            subject_totals[subject] += marks
    averages = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    for subject in averages:
        averages[subject] = subject_totals[subject] / len(student_details)
    
    
    highest_average = 0
    highest_subject = ""

    for subject, average in averages.items():
        if average > highest_average:
            highest_average = average
            highest_subject = subject

    # Step 4: Return the result
    return (highest_subject, highest_average)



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
1. Calculate how many students passed each subject (passing marks = 40 or above).
2. Calculate the pass percentage for each subject.
3. Return a dictionary containing each subject and its pass percentage.
"""

def subject_pass_percentage(student_details):
    pass_count = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    #Determining the number of passed students
    for student in student_details:
        for subject, marks in student["subjects"].items():
            if marks >= 40:
                pass_count[subject] += 1

    #Determining the Pass Percentages
    pass_percentage = {
        "Python": 0,
        "Math": 0,
        "Physics": 0
    }
    for subject, marks in pass_count.items():
        pass_percentage[subject] = (pass_count[subject] / len(student_details)) * 100
    return pass_percentage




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
1. Calculate each student's average marks across all subjects.
2. Identify the student with the highest average.
3. Return a tuple containing their name and average."""

def best_overall_student(student_details):
    student_totals = {
        "Alex": 0,
        "Sam": 0,
        "John": 0,
        "Emma": 0
    }
    #Summing up the marks
    for student in student_details:
        for name, marks in student["subjects"].items():
            student_totals[student]["name"] += marks

    #Getting the Averages
    averages = {}
    for student, marks in student_totals.items():
        averages[student] = marks / 3

    #Identification of the highest avg student
    highest_student = {}
    highest_marks = 0
    for student, marks in averages.items():
        if marks > highest_marks:
            highest_marks = marks
            highest_student[student] = marks

    return highest_student



            
