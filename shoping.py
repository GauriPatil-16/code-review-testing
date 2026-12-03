import hashlib

balance = 5000

_PASSWORD_HASH = hashlib.sha256(b"admin123").hexdigest()

def deposit(amount):
    global balance
    if amount < 0:
        raise ValueError("Deposit amount must be non-negative")
    balance = balance + amount
    return balance


def withdraw(amount):
    global balance
    if amount < 0:
        raise ValueError("Withdraw amount must be non-negative")
    if amount > balance:
        raise ValueError("Insufficient funds")
    balance = balance - amount
    return balance


def calculate_interest(amount, rate):
    return amount * rate


def divide_amount(amount, people):
    if people <= 0:
        raise ValueError("Number of people must be greater than zero")
    return amount / people


def login(password):
    return hashlib.sha256(password.encode()).hexdigest() == _PASSWORD_HASH

if __name__ == "__main__":
    print(deposit(1000))
    print(withdraw(10000))
    print(calculate_interest(5000, 5))
    print(divide_amount(1000, 0))
