from dataclasses import dataclass

@dataclass
class Loan:
    title: str
    borrower: str
    days_late: int
    returned: bool

loan = Loan("Python Basics", "Ava", 3, False)

print(loan.title)
print(loan.borrower) 