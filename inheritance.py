print("\n------------------------------Task 1----------------------------------------")

# Program 1

class Name:
    def __init__(self, firstname, lastname, nickname):
        self.first = firstname
        self.last = lastname
        self.nick = nickname
class Person(Name):
    def __init__(self, firstname, lastname, nickname, year_birth, month_birth, day_birth, age, certification):
        Name.__init__(self, firstname, lastname, nickname)
        self.year_birth = str(year_birth)
        self.month_birth = str(month_birth)
        self.day_birth = str(day_birth)
        self.age = str(age)
        self.certification = certification
    def __Name__(self):
        pass
    def show(self):
        print("First name: " + self.first)
        print("Last name: " + self.last)
        print("Nick name: " + self.nick)
        print("Date of Birth: " + f'{self.year_birth} / {self.month_birth} / {self.day_birth}')
        print("Age: " + self.age)
        print("Certification: "  + self.certification)
ob = Person("Samira", "Ebadi", "Tabrizi", 2002, 12, 28, 19, "diploma")
ob.show()

print("\n------------------------------Task 2----------------------------------------")

# Program 2

class Address(Person):
    def __init__(self, firstname, lastname, nickname,year_birth, month_birth, day_birth, age, certification, country, state, city, street):
        Person.__init__(self, firstname, lastname, nickname, year_birth, month_birth, day_birth, age, certification)
        self.country = country
        self.state = state
        self.city = city
        self.street = street
    def show(self):
        print("Country: " + self.country)
        print("State: " + self.state)
        print("City: " + self.city)
        print("Street: " + self.street)
ob = Address("Samira", "Ebadi", "Tabrizi", 2002, 12, 28, 19, "diploma", "IRAN", "Tehran", "Tehran", "Azadi")
ob.show()