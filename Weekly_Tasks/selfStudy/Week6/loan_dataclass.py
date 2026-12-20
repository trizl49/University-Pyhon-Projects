from dataclasses import dataclass


@dataclass
class Loan:
    """One library loan record."""

    title: str
    borrower: str
    days_late: int
    returned: bool


def create_sample_loans():
    return [
        Loan("Python Basics", "Ava", 3, False),
        Loan("Web Design", "Noah", 0, True),
        Loan("Data Stories", "Mia", 8, False)
    ]


def count_unreturned(loans):
    count = 0

    for loan in loans:
        if not loan.returned:
            count = count + 1

    return count


def find_loans_for_borrower(loans, borrower):
    matches = []

    for loan in loans:
        if loan.borrower == borrower:
            matches.append(loan)

    return matches


def mark_returned(loan):
    loan.returned = True
    loan.days_late = 0