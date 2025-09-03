
class ProgrammingLanguage:
    def __init__(self, name, creator, year):
        self.__name = name          
        self.__creator = creator
        self.__year = year

 
    def get_name(self):
        return self.__name

    def get_creator(self):
        return self.__creator

    def get_year(self):
        return self.__year

   
    def set_year(self, new_year):
        if isinstance(new_year, int):
            self.__year = new_year
        else:
            print("Year must be a number!")

    
    def info(self):
        return f"{self.__name} was created by {self.__creator} in {self.__year}."

   
    def usage(self):
        return f"{self.__name} can be used for general programming."



class JavaScript(ProgrammingLanguage):
    def __init__(self, creator, year, uses):
        super().__init__("JavaScript", creator, year)
        self.uses = uses

    
    def usage(self):
        return f"{self.get_name()} is commonly used for: {', '.join(self.uses)}."


class Python(ProgrammingLanguage):
    def __init__(self, creator, year, uses):
        super().__init__("Python", creator, year)
        self.uses = uses

   
    def usage(self):
        return f"{self.get_name()} is widely used for: {', '.join(self.uses)}."



js = JavaScript("Brendan Eich", 1995, ["Web Development", "Server-side", "Mobile Apps"])
py = Python("Guido van Rossum", 1991, ["Data Science", "Web Development", "AI"])

print(js.info())
print(js.usage())
print(py.info())
print(py.usage())


print("\nEncapsulation Example:")
print("Original Python year:", py.get_year())
py.set_year(2000)  
print("Updated Python year:", py.get_year())

    

