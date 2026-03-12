from datetime import datetime

def get_days_from_today(date):
    try:
        start_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        difference = today - start_date

        return difference.days

    except ValueError:
        return "Неправильний формат дати!"

# Приклад використання функці:
print(get_days_from_today("2026-3-10"))