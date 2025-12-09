########################################################
# class Pokemon:
#     def __init__(self, name, types):
#         self.name = name
#         self.types = types
#         self.is_caught = False

# squirttle = Pokemon("squirtle", ["water"])
########################################################
class Pokemon:
    def __init__(self, name, types):
        self.name = name
        self.types = types
        self.is_caught = False

    def print_pokemon(self):
        print({
            "name": self.name,   
            "types": self.types, 
            "is_caught": self.is_caught 
        })
squirtle = Pokemon("Bob",['water'])
squirtle.print_pokemon()
########################################################
########################################################
########################################################
########################################################
########################################################
########################################################
########################################################
########################################################
