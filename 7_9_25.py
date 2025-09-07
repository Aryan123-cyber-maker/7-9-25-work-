class person:
    def __init__(self, name, salary):
        self.name = name
        self.__salary= salary  # private variable

    def get_salary(self):
        return self.__salary
    

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary cannot be negative")


p1 = person("Aryan", 50000)
print(p1.name, p1.get_salary())
p1.set_salary(60000)
