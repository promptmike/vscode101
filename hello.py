from datetime import date

def say_hello(name):
    print("Hello, " + name)

say_hello("VS Code")

def say_day_of_week(date):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[date.weekday()]

say_day_of_week(date.today())