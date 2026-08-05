class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called")
    def create_obj(self):
        print("Making an object")
        obj = Employee()
        print("Fucnction end")
        return obj
print("Calling create_obj() function")
obj = Employee().create_obj()