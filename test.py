date = "10-10-2024"
date1 = "23-12-2023"
date2 = "01-10-2025"
date3 = "15-07-2024"
dates = [date, date1, date2, date3]

for date in dates:
    splited_month = int(date.split("-")[1])
    if splited_month == 10:
        print(date)
