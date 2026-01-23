import datetime

now = datetime.datetime.now()
today_date = datetime.date.today()
today_time = datetime.datetime.now().time()
custom_date = datetime.datetime(2025, 1, 23, 10, 30, 45)

print(custom_date)
print(today_time)
print(today_date)
print (now)