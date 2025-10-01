# write your code here
from monthlypayment import *
from amountofmonths import *
from loanprincipal import *
from differentiatedpayments import *
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--payment", type=float)
parser.add_argument("--principal", type=float)
parser.add_argument("--periods", type=int)
parser.add_argument("--interest", type=float)
parser.add_argument("--type")
args = parser.parse_args()

if args.type == "diff" and args.periods and args.principal and args.interest:
    if args.periods < 0 or args.principal < 0 or args.interest < 0:
        print("Incorrect parameters")
    else:
        calc_differentiated_payment(args.principal, args.interest, args.periods)
        print()
        calc_overpayment(args.principal, args.interest, args.periods)
elif args.type == "annuity" and args.payment and args.periods and args.interest:
    if args.payment < 0 or args.periods < 0 or args.interest < 0:
        print("Incorrect parameters")
    else:
        principal = calc_loan_principal(args.payment, args.periods, args.interest)
        print()
        print(f"Overpayment = {int((args.payment * args.periods) - int((principal)))}")
elif args.type == "annuity" and args.principal and args.payment and args.interest:
    if args.payment < 0 or args.principal < 0 or args.interest < 0:
        print("Incorrect parameters")
    else:
        print(amount_of_time(args.principal, args.payment, args.interest))
        months = amount_of_time(args.principal, args.payment, args.interest)
        periods = int(months[13]) * 12 + int(months[25])
        print(f"Overpayment = {int((args.payment * periods) - int((args.principal)))}")
elif args.type == "annuity" and args.principal and args.periods and args.interest:
    if args.periods < 0 or args.principal < 0 or args.interest < 0:
        print("Incorrect parameters")
    else:
        payment = num_month(args.principal, args.periods, args.interest)
        print(f"Your annuity payment = {payment}!")
        print(f"Overpayment = {int((payment * args.periods) - int((args.principal)))}")
else:
    print("Incorrect parameters")
