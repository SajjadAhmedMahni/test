
class Shape:
    def _init_(self):
        print("In shape Self =", self._class.name_)

    def show_name(self):
        print("From Shape class >>", self._class.name_)

    @classmethod
    def class_method(cls):
        print("Name >>>", cls._name_)


class Circle(Shape):
    def _init_(self):
        print("In Circle Self =", self)
        super()._init_()   # Call parent class constructor



c1 = Circle()
c1.show_name()
Circle.class_method()

print()


c2 = Circle()
c2.show_name()
c2.class_method()