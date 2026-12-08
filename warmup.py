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
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def get_balance(self) -> float:
        """Return the current balance."""
        return self.balance

ba = BankAccount("Kantawat", 20000000)
print(ba.get_balance())
print(ba.deposit(500000))
print(ba.withdraw(30000000))
print(ba.withdraw(1000000))
print(ba.get_balance())