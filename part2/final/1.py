from dataclasses import dataclass


class AccountError(Exception):
    pass


class TransactionError(AccountError):
    pass


@dataclass(frozen=True)
class Transaction:
    amount: float
    description: str


class Account:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        self._initial_balance = initial_balance
        self._transactions = []

    @property
    def balance(self):
        return self._initial_balance + sum(self._transactions)

    def add_transaction(self, transaction: Transaction):
        if self.balance + transaction.amount < 0:
            raise TransactionError("Транзакция невозможна")
        self._transactions.append(transaction.amount)

    @classmethod
    def from_csv(cls, csv_string: str):
        owner, initial_balance = csv_string.split(",")
        return cls(owner, float(initial_balance))

    def __str__(self):
        return f"Счет {self.owner}"

    def __len__(self):
        return len(self._transactions)

    def __repr__(self):
        return (
            f"Account(owner={self.owner!r}, initial_balance={self._initial_balance!r})"
        )


acc = Account("Иван", 100)


acc.add_transaction(Transaction(50, "Пополнение"))
print(acc.balance)
print(len(acc))
acc.add_transaction(Transaction(-200, "Покупка"))
