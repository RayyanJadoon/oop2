class IOString:
    def __init__(self):
        self.str1 = ""
    def get_String(self):
        self.str1 = input("Enter a string:  ")
    def print_String(self):
        result = self.str1.upper()
        print(result)

str1 = IOString()
str1.get_String()
str1.print_String()

