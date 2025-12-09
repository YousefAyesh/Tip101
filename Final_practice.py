class Pokemon:
    def __init__(self,name,pokemon_type, is_caught):
        self.name = name
        self.pokemon_type = pokemon_type
        self.is_caught = False

    def catch(self):
        self.is_caught = True

my_poke = Pokemon("Pika", "Water", False)

