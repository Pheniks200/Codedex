
class Pokemon:
    def __init__(self, entry, name, types, description, is_caught):
        self.entry = int(entry)
        self.name = str(name)
        self.types = types
        self.description = str(description)
        self.is_caught = is_caught
    def speak(self):
        print(2*self.name)

    def display_details(self):
        print("Entry Number: " + str(self.entry))
        print("Name: "+ self.name)
        print("Type: " + ", ".join(self.types))
        print("Description: "+ self.description)
        if self.is_caught == True:
          print(self.name + " has already been caught")
        else:
          print(self.name + " has not been caught yet")

Pikachu = Pokemon(25, "Pikachu", ["Electric"],"It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.",True )

Pikachu.speak()
Pikachu.display_details()