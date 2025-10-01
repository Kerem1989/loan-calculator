# Loan Calculator

A command-line loan calculator written in Python that supports both annuity and differentiated payment calculations.

## Features

- **Annuity Payments**: Calculate monthly payments with equal installments
- **Differentiated Payments**: Calculate payments that decrease over time
- **Loan Principal**: Calculate the initial loan amount based on payment parameters
- **Repayment Period**: Calculate how long it takes to repay a loan
- **Overpayment**: Calculate total interest paid over the loan period

## Installation

```bash
pip install -r requirements.txt
```

## Usage

The calculator accepts various command-line arguments:

### Calculate Differentiated Payments
```bash
python creditcalc.py --type=diff --principal=1000000 --periods=10 --interest=10
```

### Calculate Annuity Payment
```bash
python creditcalc.py --type=annuity --principal=1000000 --periods=60 --interest=10
```

### Calculate Loan Principal
```bash
python creditcalc.py --type=annuity --payment=8722 --periods=120 --interest=5.6
```

### Calculate Number of Months
```bash
python creditcalc.py --type=annuity --principal=500000 --payment=23000 --interest=7.8
```

## Arguments

- `--type`: Type of payment (`annuity` or `diff`)
- `--principal`: Loan principal amount
- `--payment`: Monthly payment amount
- `--periods`: Number of months
- `--interest`: Annual interest rate (as percentage, e.g., 10 for 10%)

## Examples

**Example 1**: Calculate differentiated payments for a $1,000,000 loan over 10 months at 10% interest
```bash
python creditcalc.py --type=diff --principal=1000000 --periods=10 --interest=10
```

**Example 2**: Calculate monthly annuity payment for a $1,000,000 loan over 60 months at 10% interest
```bash
python creditcalc.py --type=annuity --principal=1000000 --periods=60 --interest=10
```

## Project Structure

```
creditcalc/
├── creditcalc.py              # Main calculator script
├── monthlypayment.py          # Monthly payment calculations
├── differentiatedpayments.py  # Differentiated payment calculations
├── loanprincipal.py          # Loan principal calculations
├── amountofmonths.py         # Time period calculations
└── monthcalc.py              # Additional month calculations
```

## License

This project is open source and available for educational purposes.

