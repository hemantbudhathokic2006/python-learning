# Question 049: Use the datetime module to work with dates.

from datetime import date, datetime, timedelta
print(date.today())
print(datetime.now().strftime("%Y-%m-%d %H:%M"))
print(date.today() + timedelta(days=7))
