import math

def calc_differentiated_payment(principal, interest, periods):
    interestCalc = interest / (12* 100)
    for period in range(1, periods + 1):
        diffpayment = principal / periods + interestCalc * (principal - principal * (period - 1) / periods)
        print(f"Month {period}: payment is {math.ceil(diffpayment)}")

def calc_overpayment(principal, interest, periods):
    interestCalc = interest / (12* 100)
    sum = 0
    for period in range(1, periods + 1):
        diffpayment = principal / periods + interestCalc * (principal - principal * (period - 1) / periods)
        sum += math.ceil(diffpayment)
    print(f"Overpayment = {int(sum - principal)}")
