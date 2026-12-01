class Grandfather:
    def grandfather_info(self) -> str:
        print("In grandparent class Grandfather")
        return "Vasant"


class Father(Grandfather):
    def father_info(self) -> str:
        print("In parent class Father")
        return "Sujit"


class Daughter(Father):
    def daughter_info(self) -> str:
        print("In child class Daughter")
        return "Sawari"


s1 = Daughter()
print(s1.daughter_info())
print(s1.father_info())
print(s1.grandfather_info())