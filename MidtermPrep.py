# Problem 2: Build Inventory
# Write a function build_inventory() that takes in a list of product_names and a corresponding list of product_prices as parameters. The function returns a dictionary representing the inventory of a small store. Each product name in product_names should be a key in the dictionary and the corresponding value should be the item price.

# product_names[i] should be paired with product_prices[i] in the dictionary where 0 <= i <= len(product_names). You may assume that product_names and product_prices are the same length.

def build_inventory(product_names, product_prices):
    """
    Create the store dict

    take product names and assign it as a key

    take product prices and assifn it as a value to the corrosponding
    
    return the store dict
    
    """
    store = {}
    store.keys = product_names
    store.values = product_prices

    return store



product_names = ["Apple", "Banana", "Orange"]
product_prices = [0.99, 0.50, 0.75]
print(build_inventory(product_names, product_prices))
# Example Output:

{'Apple': 0.99, 'Banana': 0.5, 'Orange': 0.75}