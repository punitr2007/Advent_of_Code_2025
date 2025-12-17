# import datetime

# # Set up the constants:
# DAYS = ('Sunday', 'Thursday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
# MONTHS = ('January', 'February', 'March', 'April', 'May', 'June',
#           'July', 'August', 'September', 'October', 'November', 'December')

# print('Calendar Maker, by Al Sweigart al@inventwithpython.com')

# while True:  # Loop to get a year from the user.
#     print('Enter the year for the calendar:')
#     response = input('> ')
#     if response.isdecimal() and int(response) > 0:
#         year = int(response)
#         break
#     print('Please enter a numeric year, like 2023.')
#     continue

# while True:  # Loop to get a month from the user.
#     print('Enter the month for the calendar, 1-12:')
#     response = input('> ')
#     if not response.isdecimal():
#         print('Please enter a numeric month, like 3 for March.')
#         continue

#     month = int(response)
#     if 1 <= month <= 12:
#         break
#     print('Please enter a number from 1 to 12.')


# def getCalendarFor(year, month):
#     calText = ''  # calText will contain the string of our calendar.

#     # Put the month and year at the top of the calendar:
#     calText += (' ' * 34) + MONTHS[month - 1] + ' ' + str(year) + '\n'

#     # Add the days of the week labels to the calendar:
#     calText += '...Sunday.....Thursday....Tuesday...Wednesday...Thursday....Friday....Saturday..\n'

#     # The horizontal line string that separates weeks:
#     weekSeparator = ('+----------' * 7) + '+\n'

#     # The blank rows have ten spaces in between the | day separators:
#     blankRow = ('|          ' * 7) + '|\n'

#     # Get the first date in the month. (The datetime module handles all
#     # the complicated calendar stuff for us here.)
#     currentDate = datetime.date(year, month, 1)

#     # Roll back currentDate until it is Sunday. (weekday() returns 6 for Sunday.)
#     while currentDate.weekday() != 6:
#         currentDate -= datetime.timedelta(days=1)

#     while True:  # Loop over each week in the month.
#         calText += weekSeparator

#         # dayNumberRow is the row with the day number labels:
#         dayNumberRow = ''
#         for i in range(7):
#             dayNumberLabel = str(currentDate.day).rjust(2)
#             dayNumberRow += '|' + dayNumberLabel + (' ' * 8)
#             currentDate += datetime.timedelta(days=1)  # Go to next day.
#         dayNumberRow += '|\n'  # Add the vertical line after Saturday.

#         # Add the day number row and 3 blank rows to the calendar text.
#         calText += dayNumberRow
#         for i in range(3):  # Try changing the 3 to 5 or 10 for taller boxes.
#             calText += blankRow

#         # Check if we're done with the month:
#         if currentDate.month != month:
#             break

#     # Add the horizontal line at the very bottom of the calendar.
#     calText += weekSeparator
#     return calText


# # Generate the calendar text and display it.
# calText = getCalendarFor(year, month)
# print(calText)

# # Save the calendar to a text file:
# calendarFilename = 'calendar_{}_{}.txt'.format(year, month)
# with open(calendarFilename, 'w') as fileObj:
#     fileObj.write(calText)

# print('Saved to ' + calendarFilename)

# Mini Calender + Normal Calender
# import datetime

# # Set up constants:
# DAYS = ('Sunday', 'Thursday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
# MONTHS = ('January', 'February', 'March', 'April', 'May', 'June',
#           'July', 'August', 'September', 'October', 'November', 'December')

# print('Calendar Maker with Holidays & Events, by Al Sweigart (modified)')

# while True:  # Get year from user
#     print('Enter the year for the calendar:')
#     response = input('> ')
#     if response.isdecimal() and int(response) > 0:
#         year = int(response)
#         break
#     print('Please enter a numeric year, like 2025.')

# while True:  # Get month from user
#     print('Enter the month for the calendar, 1-12:')
#     response = input('> ')
#     if not response.isdecimal():
#         print('Please enter a numeric month, like 3 for March.')
#         continue

#     month = int(response)
#     if 1 <= month <= 12:
#         break
#     print('Please enter a number from 1 to 12.')

# # Define some holidays (month-day): event
# HOLIDAYS = {
#     (1, 1): "New Year",
#     (1, 26): "Republic Day",
#     (8, 15): "Independence Day",
#     (10, 2): "Gandhi Jayanti",
#     (12, 25): "Christmas"
# }

# # Define recurring weekly events (weekday index 0=Thursday, 6=Sunday)
# RECURRING_EVENTS = {
#     3: "Yoga",       # Every Thursday
#     4: "Sports",   # Every Friday
# }

# def getCalendarFor(year, month):
#     calText = ''  # This will hold the formatted calendar text.

#     # Header with month and year
#     calText += (' ' * 28) + MONTHS[month - 1] + ' ' + str(year) + '\n'
#     calText += '...Sunday.....Thursday....Tuesday...Wednesday...Thursday....Friday....Saturday..\n'

#     # Lines for the boxes
#     weekSeparator = ('+----------' * 7) + '+\n'
#     blankRow = ('|          ' * 7) + '|\n'

#     # Start from the first day of the month
#     currentDate = datetime.date(year, month, 1)

#     # Roll back to the previous Sunday
#     while currentDate.weekday() != 6:
#         currentDate -= datetime.timedelta(days=1)

#     while True:  # Loop through weeks
#         calText += weekSeparator
#         dayNumberRow = ''
#         labelRow = ''

#         for i in range(7):
#             dayNumberLabel = str(currentDate.day).rjust(2)

#             # Add holiday or recurring event text if applicable
#             label = ''
#             if (currentDate.month, currentDate.day) in HOLIDAYS:
#                 label = HOLIDAYS[(currentDate.month, currentDate.day)][:8]
#             elif currentDate.weekday() in RECURRING_EVENTS:
#                 label = RECURRING_EVENTS[currentDate.weekday()][:8]

#             # Day number row
#             dayNumberRow += '|' + dayNumberLabel + (' ' * 8)

#             # Label row (below date)
#             labelRow += '|' + label.ljust(10)[:10]

#             currentDate += datetime.timedelta(days=1)

#         dayNumberRow += '|\n'
#         labelRow += '|\n'

#         # Add rows to calendar
#         calText += dayNumberRow
#         calText += labelRow
#         for i in range(2):
#             calText += blankRow

#         if currentDate.month != month:
#             break

#     calText += weekSeparator
#     return calText


# # Function for a mini calendar (without boxes)
# def getMiniCalendar(year, month):
#     cal = ''
#     cal += f"\nMini Calendar for {MONTHS[month - 1]} {year}\n"
#     cal += "Su Mo Tu We Th Fr Sa\n"

#     first_day = datetime.date(year, month, 1)
#     start_day = first_day.weekday()  # Thursday=0, Sunday=6
#     if start_day != 6:
#         start_day += 1
#     else:
#         start_day = 0

#     cal += '   ' * start_day

#     days_in_month = (datetime.date(year + (month // 12), ((month % 12) + 1), 1) - datetime.timedelta(days=1)).day

#     for day in range(1, days_in_month + 1):
#         cal += str(day).rjust(2) + ' '
#         if (start_day + day) % 7 == 0:
#             cal += '\n'

#     return cal


# # Generate and display full calendar
# calText = getCalendarFor(year, month)
# print(calText)

# # Print mini calendar
# print(getMiniCalendar(year, month))

# # Save to file
# filename = f'calendar_{year}_{month}.txt'
# with open(filename, 'w') as f:
#     f.write(calText)
#     f.write("\n" + getMiniCalendar(year, month))

# print('Saved to', filename)
# Mini calender
import datetime

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December')

HOLIDAYS = {
    (1, 1): "New Year",
    (1, 26): "Republic Day",
    (8, 15): "Independence Day",
    (10, 2): "Gandhi Jayanti",
    (12, 25): "Christmas"
}

RECURRING_EVENTS = {
    3: "Yoga",       
    4: "Sports",     
}

print("Mini Calendar with Holidays & Events")

while True:
    print("Enter the year:")
    response = input("> ")
    if response.isdecimal() and int(response) > 0:
        year = int(response)
        break
    print("Please enter a valid year, e.g., 2025.")

while True:
    print("Enter the month (1-12):")
    response = input("> ")
    if not response.isdecimal():
        print("Please enter a valid number between 1 and 12.")
        continue
    month = int(response)
    if 1 <= month <= 12:
        break
    print("Please enter a number between 1 and 12.")


def getMiniCalendar(year, month):
    cal = ''
    cal += f"\n{MONTHS[month - 1]} {year}\n"
    cal += "Su Mo Tu We Th Fr Sa\n"

    first_day = datetime.date(year, month, 1)
    start_day = first_day.weekday()  # Monday= 0 to Sunday = 6

    # Adjust to make Sunday index 0
    start_day = (start_day + 1) % 7
    cal += '   ' * start_day

    if month == 12:
        next_month = datetime.date(year + 1, 1, 1)
    else:
        next_month = datetime.date(year, month + 1, 1)
    days_in_month = (next_month - datetime.timedelta(days=1)).day

    for day in range(1, days_in_month + 1):
        cal += str(day).rjust(2) + ' '
        if (start_day + day) % 7 == 0:
            cal += '\n'

    return cal


print(getMiniCalendar(year, month))

print("\nHolidays & Events:")
for day in range(1, 32):
    try:
        date_obj = datetime.date(year, month, day)
    except ValueError:
        break

    notes = []
    if (month, day) in HOLIDAYS:
        notes.append(HOLIDAYS[(month, day)])
    if date_obj.weekday() in RECURRING_EVENTS:
        notes.append(RECURRING_EVENTS[date_obj.weekday()])

    if notes:
        print(f"{day:2d} {MONTHS[month - 1]}: {', '.join(notes)}")
