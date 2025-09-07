class person:
    def __init__(self, name, account_number, salary):
        self.name = name
        self.__account_number = account_number
        self.__salary= salary

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,salary):
        if salary >=0:
            self.__salary = salary
        else:
            print("Salary cannot be negative")

acc1 = person("Aryan", "1234567890", 50000)
print(acc1.name, acc1.get_salary())
