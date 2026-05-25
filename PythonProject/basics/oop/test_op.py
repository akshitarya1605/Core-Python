class Person:

    def __init__(self):
        print("iam a constructor")
        self.name="Akshit"
        self.address="Indore"

    def get_name(self):
        print("my name is akshit")

    @classmethod
    def get_test(self):
        print("test method")



p = Person()
p.get_name()
