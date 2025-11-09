class Car:
    def __init__(self,name,model="user is loser"):
        self.name=name
        self.model= model
    def show(self):
        print(f"beautiful car is {self.name} & model is {self.model}")

c1= Car("BMW")
c2= Car("rolls royce","phantom")

c1.show()
c2.show()