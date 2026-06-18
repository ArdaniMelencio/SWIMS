import calendar
from datetime import date

def month_range(start_date : date = date.today(), number_of_months:int=6):
    
    # Set first tuple
    ranges = []
    current_month_start = start_date.replace(day=1)
    ranges.append((current_month_start, start_date))
    
    # Set current year and previous month
    year = start_date.year
    month = start_date.month-1
    
    for i in range(number_of_months - 1):
        
        if month == 0:
            month = 12
            year -= 1
            
        first_day = date(year, month, 1)
        nA, last_day = calendar.monthrange(year, month)
        ranges.append((first_day, date(year, month, last_day)))
        
        month -= 1
    
    ranges.reverse()
    
    return ranges