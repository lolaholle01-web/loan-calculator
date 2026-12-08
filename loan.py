"""Core loan maths: monthly payment and amortisation schedule."""


def monthly_payment(principal, annual_rate, years):
    """Fixed monthly payment for a loan. annual_rate is a decimal, e.g. 0.05."""
    n = years * 12
    r = annual_rate / 12
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def schedule(principal, annual_rate, years):
    """Yield (month, payment, interest, principal_paid, balance) for each month."""
    r = annual_rate / 12
    payment = monthly_payment(principal, annual_rate, years)
    balance = principal
    for month in range(1, years * 12 + 1):
        interest = balance * r
        principal_paid = payment - interest
        balance -= principal_paid
        yield month, payment, interest, principal_paid, max(balance, 0)
