from datetime import datetime


def difference(date):
    try:
        str_date = datetime.strptime(date, "%Y-%m-%d").date()
        now = datetime.now()
        now = now.toordinal()
        str_date = str_date.toordinal()
        result = str_date - now
        return result
    except ValueError:
        return None
