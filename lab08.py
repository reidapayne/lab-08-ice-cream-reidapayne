"""
Author:         Reid Payne
Date:           3/11/2026
Assignment:     Lab 08
Course:         CPSC1050
Lab Section:    001

CODE DESCRIPTION: Ice Cream Shop ordering system using classes and objects.

This lab has five phases across two files:
    scoop_city.py (Phases 1-4):
        Phase 1 (Study)     - Read the Topping class to see how a class works.
        Phase 2 (Replicate) - Implement the Container class by following the Topping pattern.
        Phase 3 (Build)     - Implement 4 methods in IceCream by following the Topping pattern.
        Phase 4 (Compose)   - Implement 2 methods in Receipt that use IceCream objects.
    lab08.py (Phase 5):
        Phase 5 (Wire Up)   - Implement the helper functions and main().
"""

from scoop_city import Topping, Container, IceCream, Receipt


# ============================================================================
# PHASE 5: WIRE IT UP (implement the helper functions and main)
# ============================================================================
# The ordering logic is split into small helper functions for readability.
# Each "ask_" function asks the customer a question and sets the answer on
# the ice cream object. ask_yes_no is provided for you.
# Implement the rest using the print statements as a guide. Between them,
# add logic to create objects, get user input, validate, and call methods.

def ask_yes_no(prompt):
    """Prints a Yes/No prompt, validates the response, returns True for Yes.
    This function is complete — study it and use it in the functions below."""
    print(prompt)
    answer = input().strip().lower()
    while answer not in ["yes", "no"]:
        print("Please input Yes or No!")
        answer = input().strip().lower()
    return answer == "yes"


def ask_flavor(ice_cream):
    """Asks the customer which flavor they want, validates, and sets it."""

    print("What flavor of ice cream would you like to order?")
    print(f"Your options are: {', '.join(ice_cream.get_options())}.")
    
    flavor = input().strip().lower()
    while flavor not in ice_cream.get_options():
        print("Please put in a valid ice cream flavor.")
        flavor = input().strip().lower()
    ice_cream.set_flavor(flavor)


def ask_deluxe(ice_cream):
    """Asks the customer if they want deluxe brand and sets it.

    Hint: Use ask_yes_no() and pass the result to ice_cream.set_deluxe_brand().
        The prompt is: "Would you like the deluxe brand? (Yes/No)"
    """
    ice_cream.set_deluxe_brand(ask_yes_no("Would you like the deluxe brand? (Yes/No)"))

def ask_scoops(ice_cream):
    """Asks the customer how many scoops they want, validates, and sets it."""

    print("How many scoops would you like to order?")
    num_scoops = int(input())

    while num_scoops <= 0:
        print("Please enter a number greater than 0")
        num_scoops = int(input())
    ice_cream. set_num_scoops(num_scoops)


def ask_toppings(ice_cream):
    """Asks the customer for toppings until they say 'done', adding each to the ice cream."""

    print("Which toppings would you like? Enter done if you do not want any.")
    topping = Topping()
    print(f"Your options are: {', '.join(topping.get_options())}.")

    topping_type = input().strip().lower()

    while topping_type != "done":
        if not topping.is_available(topping_type):
            print("Please put in a valid topping type.")
        else:
            topping = Topping()
            topping.set_type(topping_type)
            ice_cream.add_topping(topping)
            print(f"Topping {topping.get_type()} added for ${topping.get_cost():.2f}")
            print("Enter done if you are done selecting toppings, or enter another topping.")
        
        topping_type = input().strip().lower()


def ask_container(ice_cream):
    """Asks the customer which container they want, validates, and sets it."""

    print("What container would you like?")
    container = Container()
    print(f"Your options are: {', '.join(container.get_options())}.")
    container_type = input().strip().lower()
    while container_type not in container.get_options():
        print("Please put in a valid container type.")
        container_type = input().strip().lower()
    container.set_type(container_type)
    ice_cream.set_container(container)

def confirm_order(ice_cream):
    """Shows the ice cream summary and asks the customer to confirm.
    Returns True if confirmed, False otherwise.

    Hint: print the ice cream, then use ask_yes_no to get confirmation."""

    print("Your ice cream:")
    print(ice_cream)
    return ask_yes_no("Is this correct? (Yes/No)")


def build_ice_cream():
    """Creates an IceCream and asks the customer for each detail.

    Steps:
        1. Create an IceCream object
        2. Call ask_flavor(ice_cream)
        3. Call ask_deluxe(ice_cream)
        4. Call ask_scoops(ice_cream)
        5. Call ask_toppings(ice_cream)
        6. Call ask_container(ice_cream)
        7. Return the ice cream
    """
    ice_cream = IceCream()
    ask_flavor(ice_cream)
    ask_deluxe(ice_cream)
    ask_scoops(ice_cream)
    ask_toppings(ice_cream)
    ask_container(ice_cream)
    return ice_cream


def main():

    print("Welcome to Adkins' Scoop City!")
    print("What is your name?")
    # Store the customer's name in customer_name, then set it on the receipt

    name = input().strip()
    receipt = Receipt()
    receipt.set_name(name)
    ordering = True
    while ordering:
        ice_cream = build_ice_cream()
        if confirm_order(ice_cream):
            receipt.add(ice_cream)

    # Order loop: use ordering as your loop variable
    # Inside: build_ice_cream, confirm_order, add to receipt

        print("Your order so far:")
        print(receipt)
        ordering = ask_yes_no("Would you like to order another ice cream? (Yes/No)")

    print(receipt)
    # Hint: Use print(receipt) to display the receipt (Receipt has __str__)

    # Use ask_yes_no("Would you like to order another ice cream? (Yes/No)")

    # After loop ends, print final receipt with print(receipt)

# Runs main
if __name__ == "__main__":
    main()
