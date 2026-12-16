"""Create:

January 26, 1950

Then print:
Year: 1950
Month: 1
Day: 26

using:
.year.month.day


No strftime() this time."""

import datetime as dt
import random as rd


specified_date = dt.date(1950, 1, 26)
print (specified_date.year)
print (specified_date.month)
print (specified_date.day)

"""Create a datetime representing:

December 31, 2026 at 11:45:30 PM

Store it in a variable, print the complete datetime, and then
separately print its hour, minute, and second."""

date_and_time = dt.datetime(2026, 12, 31, 23, 45, 30)
print (date_and_time)
print (date_and_time.hour)
print (date_and_time.minute)
print (date_and_time.second)


"""Create this:
starting_date = dt.date(2026, 12, 20)


Then calculate and print the date 15 days after starting_date.

Don't calculate the resulting date yourself. Let timedelta do it. 👀"""

starting_date = dt.date(2026, 12, 20)
after_15_days = starting_date + dt.timedelta(days = 15)

print (after_15_days)


"""You have:
start_date = dt.date(2026, 12, 25)end_date = dt.date(2027, 2, 10)


Calculate the difference and print only the number of days between them."""

strt_date = dt.date(2026, 12, 15)
end_date = dt.date(2027, 2, 10)

time_difference = end_date - strt_date

print (time_difference.days)

"""Create:
independence_day = dt.date(1947, 8, 15)


Then print:
1. Its weekday() number
2. Its full weekday name using strftime()"""

independence_day = dt.date(1947, 8, 15)

weekday_no = independence_day.weekday()
weekday = independence_day.strftime("%A")
print (weekday_no)
print (weekday)


"""You receive this string:
user_date = "31/01/2027"


Convert it into a datetime object using strptime().

Then print:
converted_date
converted_date.year
converted_date.month
converted_date.day


You'll need to figure out the correct format string from:
31/01/2027"""

user_date = "31/01/2027"

formatted_date = dt.datetime.strptime(user_date, "%d/%m/%Y")

print (formatted_date)
print (formatted_date.year)
print (formatted_date.month)
print (formatted_date.day)


"""You've received:
appointment = "14/02/2027 09:45 AM"


Convert it into a datetime object.

Then print the complete datetime:
year
month
day
hour
minute"""

user_input = "14/02/2027 09:45 AM"
formatted_data = dt.datetime.strptime (
    user_input,
    "%d/%m/%Y %I:%M %p"
)
print (formatted_data.year)
print (formatted_data.month)
print (formatted_data.day)
print (formatted_data.hour)
print (formatted_data.minute) 

"""Create:
launch = dt.datetime(2027, 4, 15, 14, 30, 45)


Extract the date and time into two 
separate variables using .date() and .time(), then print both."""


launch = dt.datetime(2027, 4, 15, 14, 30, 45)

launch_date = launch.date()
launch_time = launch.time()

print (launch_date)
print (launch_time)


"""Start with:
meeting = dt.datetime(2027, 3, 10, 11, 30, 0)


Using one replace() call, change the meeting to:

March 15, 2027 at 4:45 PM

Keep the year and month untouched.

Then print both meeting and your new 
datetime so you can see that the original wasn't modified. 👀"""

meeting = dt.datetime(2027, 3, 10, 11, 30, 0)
new_date = meeting.replace(
    day = 15,
    hour = 16,
    minute = 45
)
print (new_date)


"""Given:
today = dt.date(2027, 3, 20)deadline = dt.date(2027, 3, 15)


Write an if/else that prints:
The deadline has passed

or:
The deadline has not passed

depending on the dates."""

today = dt.date(2027, 3, 20)
deadline = dt.date(2027, 3, 15)
if deadline > today:
    print ("The deadline has not passed")
elif deadline < today:
    print ("The deadline has passed")

"""Create:
created_at = dt.datetime(2027, 5, 10, 19, 25, 30)


Convert it to an ISO-formatted string using .isoformat() and print it."""

created_at = dt.datetime(2027, 5, 10, 19, 25, 30)

print (created_at.isoformat())


import json
"""Make your own dictionary called:
profile


Give it these four pieces of information:
- "name"
- "age"
- "skills" → make this a list containing at least 3 skills
- "student" → Boolean
Then:
1. Convert profile to JSON using json.dumps().
2. Store the result in json_profile.
3. Print json_profile.
4. Print type(profile).
5. Print type(json_profile)."""

profile = {
    "Name": "Joyjit Das",
    "Age" : 19,
    "Skills": ["Python", "C", "SQL"],
    "Student": True
}
json_profile = json.dumps(profile)
print (json_profile)

"""Use the json_profile you just created.

Convert it back into a Python object using json.loads(), store it as:
converted_profile


Then print:
converted_profile
type(converted_profile)


Finally, access and print only the skills list from converted_profile."""

converted_profile = json.loads(json_profile)
print (converted_profile)
print (type(converted_profile))

print (converted_profile["Skills"])
"""Use your existing profile dictionary and write it into:
my_profile.json
using:
json.dump()
Use indent=4 too."""

with open ("json_profile", "w") as file:
    json.dump(profile, file, indent = 4)

"""Load the file you just created into loaded_profile, then:
print(loaded_profile)
print(type(loaded_profile))
print(loaded_profile["Skills"])
"""
with open ("json_profile", 'r') as file:
    loaded_profile = json.load(file)

print (loaded_profile)
print (type(loaded_profile))

