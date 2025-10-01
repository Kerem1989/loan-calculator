import math

def num_month(loan, month, interest):
    interestCalc = (interest / 100) / 12
    payment_per_month = loan * (interestCalc*(1 + interestCalc)**month) / ((1 + interestCalc)**month - 1)
    return (math.ceil(payment_per_month))