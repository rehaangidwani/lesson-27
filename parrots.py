class parrot:
    species="parrot"
    def __init__(self,name,age):
        self.name=name
        self.age=age
ob=parrot("Mithu",7)
ob2=parrot("kathu",11)
print("the name of the first bird is ",ob.name,"and his age is ",ob.age)
print("the name of the second bird is",ob2.name,"and his age is",ob2.age)
print("the species of the first object is",ob.species)
print("the species of the second object is",ob2.species)
    