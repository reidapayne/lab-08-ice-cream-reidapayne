"""
    Lab 08 Testing - by Nathan Gaertner
    
    You can use this code to test your classes in scoop_city.py.
    Simply uncomment functions in testing_main() as you implement classes in scoop_city.
    This file is not autograded, it is only here to help you test your code as you write it.
"""

from scoop_city import Topping, Container, IceCream, Receipt

def test_Container():
    """ Tests Container class """
    
    # Initialize Conatiner
    print("-"*5, "Testing Container Class!", "-"*5)
    print("\nInitializing Container...")
    container = Container()
    print(f"Type initialized to {container.get_type()}")
    print(f"Cost initialized to {container.get_cost()}")
    print(f"Initalized options: {" ".join(container.get_options())}")
    
    # Test Waffle Cone Type
    container.set_type("waffle cone")
    print("\nSet container type to waffle cone!")
    print(f"Current container type is: {container.get_type()}")
    
    # Test cup Type
    container.set_type("cup")
    print("\nSet container type to cup!")
    print(f"Current container type is: {container.get_type()}")
    
    # Test cone Type
    container.set_type("cone")
    print("\nSet container type to cone!")
    print(f"Current container type is: {container.get_type()}")
    
    # Test Invalid Input: "Banana Type"
    container.set_type("Banana")
    print("\nTested invalid input: Tried to set type to Banana!")
    print(f"Current container type is {container.get_type()}")
    
def test_IceCream():
    """ Tests IceCream class """
    # Initialize IceCream
    print("-"*5, "Testing IceCream Class!", "-"*5)
    print("\nInitializing IceCream...")
    ice_cream = IceCream()
    print("Successfully initialized IceCream!")
    print(f"Initalized options: {" ".join(ice_cream.get_options())}")
    
    # Test Vanilla flavor
    ice_cream.set_flavor("vanilla")
    print("\nSet ice_cream flavor to waffle cone!")
    print(f"Current ice_cream flavor is: {ice_cream.get_flavor()}")
    
    # Test chocolate flavor
    ice_cream.set_flavor("chocolate")
    print("\nSet ice_cream flavor to chocolate!")
    print(f"Current ice_cream flavor is: {ice_cream.get_flavor()}")
    
    # Test strawberry flavor
    ice_cream.set_flavor("strawberry")
    print("\nSet ice_cream flavor to strawberry!")
    print(f"Current ice_cream flavor is: {ice_cream.get_flavor()}")
    
    # Test Invalid Input: "Rocky Road"
    ice_cream.set_flavor("Rocky Road")
    print("\nTested invalid input! Tried to set flavor to Rocky Road!")
    print(f"Current ice_cream flavor is: {ice_cream.get_flavor()}")
    
    # Test full __str__ function
    print("\n*** Testing IceCream __str__ Function:")
    print(ice_cream)
    
    # Test __str__ after setting values
    print("*** Testing IceCream again, setting values")
    print(f"Set scoops to 3\nSet price per scoop to 1\nSet toppings to sprinkles\nSet container to cone")
    ice_cream.set_num_scoops(3)
    ice_cream.set_price_per_scoop(1.00)
    t = Topping()
    t.set_type("sprinkles")
    ice_cream.add_topping(t)
    c = Container()
    c.set_type("cone")
    ice_cream.set_container(c)
    print(ice_cream)

def test_Receipt():
    """ Tests Receipt class """
    print("-"*5, "Testing Receipt Class!", "-"*5)
    
    # Build Ice Cream 1
    container = Container()
    container.set_type("cup")
    topping = Topping()
    topping.set_type("Gummy bears")
    ice_cream = IceCream()
    ice_cream.set_flavor("Chocolate")
    ice_cream.set_num_scoops(3)
    ice_cream.set_container(container)
    ice_cream.add_topping(topping)

    # Build Ice Cream 2
    container2 = Container()
    container2.set_type("waffle cone")
    ice_cream2 = IceCream()
    ice_cream2.set_flavor("vanilla")
    ice_cream2.set_num_scoops(2)
    ice_cream2.set_container(container2)
    ice_cream.set_price_per_scoop(1.00)
    ice_cream2.set_price_per_scoop(2.00)
    
    # Initialize Receipt and add ice creams
    receipt = Receipt()
    receipt.add(ice_cream)
    receipt.add(ice_cream2)
    
    # Print Receipt
    print(receipt)
    print("The final total above should have been $8.45")

def testing_main():
    """ Tests class methods in scoop_city.py """
    print("*"*5, "Testing Scoop City Classes!", "*"*5, "\n")
    # test_Container()
    # test_IceCream()
    # test_Receipt()

if __name__ == "__main__":
    testing_main()