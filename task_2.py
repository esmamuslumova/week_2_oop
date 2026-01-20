class EMPOYEE:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def show_info(self):
        return f"Name: {self.name}, Salary: ${self.salary}"
class MANAGER(EMPOYEE):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def show_info(self):
        return f"{super().show_info()}, Team Size: {self.team_size}"

emproyee = EMPOYEE("Esma", 5000)
manager = MANAGER("Shafa", 8000, 10)

print(emproyee.show_info())
print(manager.show_info())
