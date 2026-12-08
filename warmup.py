def sum_even(numbers: list) -> int:
    c=len(numbers)
    i=0
    sum=0
    while c>i:
        if numbers[i]%2==0:
            sum+=numbers[i]
        i+=1
    return sum

numbers=[1,3,5,7,9,2,4,6,8]
print(sum_even(numbers))

class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        # TODO (Commit 3): Store owner and initial balance
        pass

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        # TODO (Commit 3): Implement deposit
        pass

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        # TODO (Commit 3): Implement withdraw
        pass

    def get_balance(self) -> float:
        """Return the current balance."""
        # TODO (Commit 3): Return balance
        pass