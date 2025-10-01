import math

def amount_of_time(loan, payment, interest):
    interestCalc = interest / (12* 100)
    calc1 = payment / (payment - interestCalc * loan)
    calc2 = 1 + interestCalc
    months = math.log(calc1) / math.log(calc2)
    months = math.ceil(months)
    return convertMonthToYear(months)

def convertMonthToYear(month):
    year = 0
    while month >= 12:
        month -= 12
        year += 1
    return f"It will take {year} years and {month} months to repay this loan!"