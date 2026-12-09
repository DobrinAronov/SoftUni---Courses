from project.delicacies.delicacy import Delicacy


class Stolen(Delicacy):
    PORTION = 250

    def __init__(self, name: str, price: float, portion=PORTION):
        super().__init__(name, portion, price)

    def details(self):
        return f"Stolen {self.name}: 250g - {self.price:.2f}lv."