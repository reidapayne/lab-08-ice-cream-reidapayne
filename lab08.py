"""
Author:         YOUR NAME
Date:           DATE
Assignment:     Lab 08
Course:         CPSC1050
Lab Section:    SECTION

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

    print("Please put in a valid ice cream flavor.")


def ask_deluxe(ice_cream):
    """Asks the customer if they want deluxe brand and sets it.

    Hint: Use ask_yes_no() and pass the result to ice_cream.set_deluxe_brand().
        The prompt is: "Would you like the deluxe brand? (Yes/No)"
    """
    pass


def ask_scoops(ice_cream):
    """Asks the customer how many scoops they want, validates, and sets it."""

    print("How many scoops would you like to order?")

    print("Please enter a number greater than 0")


def ask_toppings(ice_cream):
    """Asks the customer for toppings until they say 'done', adding each to the ice cream."""

    print("Which toppings would you like? Enter done if you do not want any.")
    # Hint: Create a Topping() to access get_options(), then use ', '.join()
    print(f"Your options are: {', '.join(topping.get_options())}.")

    print("Please put in a valid topping type.")

    # Hint: Use ice_cream.add_topping(topping) to add each topping one at a time
    print(f"Topping {topping.get_type()} added for ${topping.get_cost():.2f}")
    print("Enter done if you are done selecting toppings, or enter another topping.")


def ask_container(ice_cream):
    """Asks the customer which container they want, validates, and sets it."""

    print("What container would you like?")
    # Hint: Create a Container() to access get_options(), then use ', '.join()
    print(f"Your options are: {', '.join(container.get_options())}.")

    print("Please put in a valid container type.")


def confirm_order(ice_cream):
    """Shows the ice cream summary and asks the customer to confirm.
    Returns True if confirmed, False otherwise.

    Hint: print the ice cream, then use ask_yes_no to get confirmation."""

    print("Your ice cream:")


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
    pass


def main():

    print("Welcome to Adkins' Scoop City!")
    print("What is your name?")
    # Store the customer's name in customer_name, then set it on the receipt

    # Order loop: use ordering as your loop variable
    # Inside: build_ice_cream, confirm_order, add to receipt

    print("Your order so far:")
    # Hint: Use print(receipt) to display the receipt (Receipt has __str__)

    # Use ask_yes_no("Would you like to order another ice cream? (Yes/No)")

    # After loop ends, print final receipt with print(receipt)

# Runs main
if __name__ == "__main__":
    main()
