
from datetime import date

def days_between_dates(date1_tuple, date2_tuple):
    """
    Calculates the number of days between two dates given as tuples (d, m, y).
    The order of the dates does not matter.
    """
    
    d1, m1, y1 = date1_tuple
    d2, m2, y2 = date2_tuple

    
    date1 = date(y1, m1, d1)
    date2 = date(y2, m2, d2)

    difference = date2 - date1

    
    return abs(difference.days)


date_tuple_1 = (10, 5, 2023)
date_tuple_2 = (10, 7, 2025) 


days_difference = days_between_dates(date_tuple_1, date_tuple_2)


print(f"The number of days between {date_tuple_1} and {date_tuple_2} is: {days_difference} days")




                      
                      
