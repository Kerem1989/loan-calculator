import math

def amount_of_time(loan, payment):
    months = (loan / payment)
    return print(f"It will take {math.ceil(months)} months to repay the loan")

def num_month(loan, month):
    payment_per_month = loan / month
    last_payment = loan - (math.ceil(payment_per_month) * (month - 1))
    if math.ceil(payment_per_month) == math.ceil(last_payment):
        return print(f"Your monthly payment: {math.ceil(payment_per_month)}")
    elif math.ceil(payment_per_month) != math.ceil(last_payment):
        return print(f"Your monthly payment: {math.ceil(payment_per_month)} and the last payment: {last_payment}")
    return None

