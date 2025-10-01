
def calc_loan_principal(payment, periods, interest):
    interestCalc = interest / (12* 100)
    principal = payment / (interestCalc * (1 + interestCalc)**periods / ((1 + interestCalc)**periods - 1))
    print(f"Your loan principal = {int(principal)}!")
    return principal
