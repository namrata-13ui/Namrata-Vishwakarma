# Father Class
class Father:
    def property(self):
        print("Father has property")

    def business(self):
        print("Father runs a business")


# Son Class
class Son(Father):
    def study(self):
        print("Son is studying")


# Daughter Class
class Daughter(Father):
    def dance(self):
        print("Daughter is dancing")


# GrandChild Class (Hybrid Inheritance)
class GrandChild(Son, Daughter):
    def gaming(self):
        print("GrandChild is gaming")


# Object of GrandChild
gc = GrandChild()
# Call all methods
gc.property()
gc.business()
gc.study()
gc.dance()
gc.gaming() 