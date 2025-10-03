class Shape:
    def _init_(self):
        print("In shape Self =", self)

    def show_name(self):
        print("From Shape class >>", self._class.name_)


class Extra:
    pass


class Circle(Shape, Extra):
    def _init_(self):
        print("In Circle Self =", self)
        # call parent constructor
        super()._init_()

    def show_name(self):
        super().show_name()


# Create object
c = Circle()
c.show_name()

# Again create another object
c2 = Circle()
c2.show_name()

# Print class name from instance
print("Name >>>", c._class.name_)

# Print class name using cls
print("Name >>>", Circle._name_)

# Print Method Resolution Order (MRO)
print(Circle._mro_)