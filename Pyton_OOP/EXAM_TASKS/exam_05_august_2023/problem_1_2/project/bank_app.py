from project.clients.adult import Adult
from project.clients.base_client import BaseClient
from project.clients.student import Student
from project.loans.base_loan import BaseLoan
from project.loans.mortgage_loan import MortgageLoan
from project.loans.student_loan import StudentLoan


class BankApp:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.loans: list[BaseLoan] = []
        self.clients: list[BaseClient] = []

    def add_loan(self, loan_type: str) -> str:
        loan_class = {"StudentLoan": StudentLoan, "MortgageLoan": MortgageLoan}.get(loan_type)

        if loan_class is None:
            raise Exception("Invalid loan type!")

        new_loan = loan_class()
        self.loans.append(new_loan)
        return f"{loan_type} was successfully added."

    def add_client(self, client_type: str, client_name: str, client_id: str, income: float) -> str:
        client_class = {"Student": Student, "Adult": Adult}.get(client_type)

        if client_class is None:
            raise Exception("Invalid client type!")

        if len(self.clients) >= self.capacity:
            return "Not enough bank capacity."

        new_client = client_class(client_name, client_id, income)
        self.clients.append(new_client)
        return f"{client_type} was successfully added."

    def grant_loan(self, loan_type: str, client_id: str) -> str:
        client = self.find_client_by_id(client_id, self.clients)

        if isinstance(client, Student) and loan_type != "StudentLoan":
            raise Exception("Inappropriate loan type!")

        if isinstance(client, Adult) and loan_type != "MortgageLoan":
            raise Exception("Inappropriate loan type!")

        loan = next((l for l in self.loans if l.__class__.__name__ == loan_type), None)
        self.loans.remove(loan)
        client.loans.append(loan)
        return f"Successfully granted {loan_type} to {client.name} with ID {client.client_id}."

    def remove_client(self, client_id: str) -> str:
        client = self.find_client_by_id(client_id, self.clients)

        if client is None:
            raise Exception("No such client!")

        if client.loans:
            raise Exception("The client has loans! Removal is impossible!")

        self.clients.remove(client)
        return f"Successfully removed {client.name} with ID {client_id}."

    def increase_loan_interest(self, loan_type: str) -> str:
        selected_loans = [l for l in self.loans if l.__class__.__name__ == loan_type]

        for loan in selected_loans:
            loan.increase_interest_rate()

        return f"Successfully changed {len(selected_loans)} loans."

    def increase_clients_interest(self, min_rate: float) -> str:
        selected_clients = [c for c in self.clients if c.interest < min_rate]

        for client in selected_clients:
            client.increase_clients_interest()

        return f"Number of clients affected: {len(selected_clients)}."

    def get_statistics(self):
        output = [
            f"Active Clients: {len(self.clients)}",
            f"Total Income: {sum(c.income for c in self.clients):.2f}",
            f"Granted Loans: {sum(len(c.loans) for c in self.clients)},"
            f" Total Sum: {sum(l.amount for c in self.clients for l in c.loans):.2f}",
            f"Available Loans: {len(self.loans)}, Total Sum: {sum(l.amount for l in self.loans):.2f}",
            f"Average Client Interest Rate: {sum(c.interest for c in self.clients) / len(self.clients) if self.clients else 0:.2f}"
        ]

        return '\n'.join(output)

    @staticmethod
    def find_client_by_id(current_id, collection):
        return next((c for c in collection if c.client_id == current_id), None)
