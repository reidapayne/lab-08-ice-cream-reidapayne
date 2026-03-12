# ============================================================================
# PHASE 1: STUDY THIS CLASS (already complete — read it carefully!)
# ============================================================================
# The Topping class is fully implemented for you. Study how __init__ sets up
# attributes, how set_type updates both the type and cost, and how getters
# return attribute values. You will follow this same pattern in Phase 2.

class Topping:
    def __init__(self):
        """Initializes the topping's type, cost, and options."""
        self.type = ""
        self.cost = 0.0
        self.options = ["sprinkles", "gummy bears", "oreos"]

    def is_available(self, type):
        """Returns True if the store carries this topping, False otherwise."""
        return type.lower() in self.options

    def get_options(self):
        """Returns the list of available topping options."""
        return self.options

    def set_type(self, type):
        """Sets the type of the topping and the cost of the topping.
        Does nothing if the type is not a valid topping."""
        if not self.is_available(type):
            return
        self.type = type.lower()
        if self.type == "sprinkles":
            self.cost = 0.15
        elif self.type == "gummy bears":
            self.cost = 0.45
        elif self.type == "oreos":
            self.cost = 0.38

    def get_type(self):
        """Returns the type of the topping."""
        return self.type

    def get_cost(self):
        """Returns the cost of the topping."""
        return self.cost


# ============================================================================
# PHASE 2: REPLICATE THIS CLASS (implement the 2 methods marked TODO)
# ============================================================================
# The Container class follows the EXACT same pattern as Topping above.
# Study Topping carefully, then implement the two TODOs below.
# The valid containers and their costs are:
#     "cup"         -> $0.00
#     "cone"        -> $0.50
#     "waffle cone" -> $1.00

class Container:

    # TODO #1: Implement __init__
    def __init__(self):
        """Initializes the container's type, cost, and options.

        Attributes to initialize:
            self.type (str): defaults to ""
            self.cost (float): defaults to 0.0
            self.options (list): defaults to ["cup", "cone", "waffle cone"]

        Hint: This is identical to Topping.__init__.
        """
        self.type = ""
        self.cost = 0.0
        self.options = ["cup", "cone", "waffle cone"]

    def is_available(self, type):
        """Returns True if the store carries this container, False otherwise."""
        return type.lower() in self.options

    def get_options(self):
        """Returns the list of available container options."""
        return self.options

    # TODO #2: Implement set_type
    def set_type(self, type):
        """Sets the type of the container and the cost of the container.
        Does nothing if the type is not a valid container.

        Steps:
            1. Guard: if is_available(type) is False, return immediately
            2. Set self.type to type.lower()
            3. Set self.cost based on the container type:
                - "cup"         -> 0.00
                - "cone"        -> 0.50
                - "waffle cone" -> 1.00

        Hint: This follows the exact same pattern as Topping.set_type.
        """
        if not self.is_available(type):
            return
    
        self.type = type.lower()
        if self.type == "cup":
            self.cost = 0.00
        elif self.type == "cone":
            self.cost = 0.50
        elif self.type == "waffle cone":
            self.cost = 1.00

    def get_type(self):
        """Returns the type of the container."""
        return self.type

    def get_cost(self):
        """Returns the cost of the container."""
        return self.cost


# ============================================================================
# PHASE 3: BUILD THIS CLASS (implement the 4 methods marked TODO)
# ============================================================================
# The IceCream class represents an ice cream order. Some methods are already
# implemented for you (getters, setters, is_available). You need to
# implement __init__, set_flavor, calc_total, and __str__.
#
# Hint: Look at how Topping.__init__ and Topping.set_type work — your
# implementations will follow the same patterns, just with more attributes.

class IceCream:

    # TODO #3: Implement __init__
    def __init__(self):

        """Initializes the IceCream object with default attribute values.
        """
        
        self.flavor = ""
        self.num_scoops = 0
        self.price_per_scoop = 0.0
        self.is_deluxe_brand = False
        self.toppings = []
        self.container = None
        self.options = ["vanilla", "chocolate", "strawberry"]


    def is_available(self, flavor):
        """Returns True if the store carries this flavor, False otherwise."""
        return flavor.lower() in self.options

    def get_options(self):
        """Returns the list of available flavor options."""
        return self.options

    # TODO #4: Implement set_flavor
    def set_flavor(self, flavor):
        """Sets the flavor and price_per_scoop based on the flavor chosen.
        Does nothing if the flavor is not valid.

        Steps:
            1. Guard: if is_available(flavor) is False, return immediately
            2. Set self.flavor to flavor.lower()
            3. Set self.price_per_scoop based on the flavor:
                - "vanilla"    -> 1.05
                - "chocolate"  -> 1.12
                - "strawberry" -> 1.32

        Hint: Look at how Topping.set_type sets both self.type and self.cost.
        This method does the same thing — sets two attributes based on input.
        """
        
        if not self.is_available(flavor):
            return
        self.flavor = flavor.lower()
        if self.flavor == "vanilla":
            self.price_per_scoop = 1.05
        elif self.flavor == "chocolate":
            self.price_per_scoop = 1.12
        elif self.flavor == "strawberry":
            self.price_per_scoop = 1.32



    def get_flavor(self):
        """Returns the flavor of the IceCream."""
        return self.flavor

    def set_num_scoops(self, num_scoops):
        """Sets the number of scoops the IceCream has.
        Does nothing if num_scoops is not greater than 0."""
        if num_scoops <= 0:
            return
        self.num_scoops = num_scoops

    def get_num_scoops(self):
        """Returns the number of scoops the IceCream has."""
        return self.num_scoops

    def set_price_per_scoop(self, price_per_scoop):
        """Sets the price per scoop of the IceCream."""
        self.price_per_scoop = price_per_scoop

    def get_price_per_scoop(self):
        """Returns the price per scoop of IceCream."""
        return self.price_per_scoop

    def set_deluxe_brand(self, deluxe):
        """Sets whether or not the IceCream is deluxe."""
        self.is_deluxe_brand = deluxe

    def get_deluxe_brand(self):
        """Returns True if the IceCream is deluxe, False otherwise."""
        return self.is_deluxe_brand

    def add_topping(self, topping):
        """Adds a single Topping object to this IceCream's toppings list."""
        self.toppings.append(topping)

    def get_toppings(self):
        """Returns the list of toppings the IceCream has."""
        return self.toppings

    def set_container(self, container):
        """Sets the Container object for this IceCream."""
        self.container = container

    def get_container(self):
        """Returns the Container object for this IceCream."""
        return self.container

    # TODO #5: Implement calc_total
    def calc_total(self):
        """Calculates and returns the total cost of this ice cream.

        Steps:
            1. Start with: num_scoops * price_per_scoop
            2. If is_deluxe_brand is True, multiply that result by 1.42
            3. Add each topping's cost (use topping.get_cost() for each)
            4. If self.container is not None, add the container's cost
            5. Return the total
        """
        
        total_price = self.num_scoops * self.price_per_scoop

        if self.is_deluxe_brand:
            total_price *= 1.42
        
        for topping in self.toppings:
            total_price += topping.get_cost()

        if self.container != None:
            total_price += self.container.get_cost()

        return total_price

        

    # TODO #6: Implement __str__
    def __str__(self):
        """Returns a formatted string representation of this ice cream.

        __str__ is a special Python method. When you call print() on an object,
        Python automatically calls that object's __str__ method to get the
        string to display. For example:
            ice_cream = IceCream()
            print(ice_cream)  # Python calls ice_cream.__str__() and prints the result

        The returned string must follow this EXACT format (including \n):
            \nFlavor: {self.flavor}
            \nScoops: {self.num_scoops}
            \nDeluxe: {self.is_deluxe_brand}
            \nToppings: {each topping's get_type() separated by spaces, or "NONE" if empty}
            \nContainer: {self.container.get_type() if self.container else "NONE"}
            \nTotal: ${self.calc_total():.2f}\n

        Steps:
            1. Create an empty string variable: info = ""
            2. Append each line to info using += and f-strings
            3. For toppings: loop through self.toppings and add each type
               If self.toppings is empty, add "NONE" instead
            4. For container: if self.container exists, show its type; otherwise "NONE"
            5. Return info

        Hint: Study how Topping.get_type() and Topping.get_cost() work — you
        will call those methods on each topping in self.toppings.
        """

        info = ""
        info += f"\nFlavor: {self.flavor}"
        info += f"\nScoops: {self.num_scoops}"
        info += f"\nDeluxe: {self.is_deluxe_brand}"
        info += "\nToppings: "

        if not self.toppings:
            info += "NONE"
        else:
            info += " ".join(t.get_type() for t in self.toppings)
        info += f"\nContainer: {self.container.get_type() if self.container else 'NONE'}"
        info += f"\nTotal: ${self.calc_total():.2f}\n"
        return info
        
        
        


# ============================================================================
# PHASE 4: COMPOSE THIS CLASS (implement the 2 methods marked TODO)
# ============================================================================
# The Receipt class holds a customer name and a list of IceCream objects.
# __init__, set_name, and add are done for you. You need to implement
# calc_total (which loops over ice creams) and __str__.

class Receipt:
    def __init__(self):
        """Initializes the receipt with an empty name and empty ice cream list."""
        self.name = ""
        self.ice_creams = []

    def set_name(self, name):
        """Sets the name of the customer on the receipt.
        Does nothing if the name is empty."""
        if not name.strip():
            return
        self.name = name

    def add(self, ice_cream):
        """Adds an IceCream object to the receipt's list."""
        self.ice_creams.append(ice_cream)

    # TODO #7: Implement calc_total
    def calc_total(self):
        """Calculates and returns the total price of ALL ice creams on the receipt.

        Steps:
            1. Start a total at 0
            2. Loop through self.ice_creams
            3. Add each ice cream's calc_total() to the running total
            4. Return the total
        """
        
        total = 0.0
        for i in self.ice_creams:
            total += i.calc_total()
        return total

    # TODO #8: Implement __str__
    def __str__(self):
        """Returns a formatted string representation of the full receipt.

        This follows the same __str__ pattern you used in IceCream (TODO #6).
        Instead of printing directly, build a string and return it.

        The returned string must follow this EXACT format:
            \nAdkins' Scoop City Receipt\n
            Customer Name: {self.name}\n
            {str(each ice cream) + "\n" for each ice cream}
            Final Total: ${self.calc_total():.2f}

        Steps:
            1. Create a string variable: info = "\nAdkins' Scoop City Receipt\n"
            2. Append the customer name line with a trailing \n
            3. Loop through self.ice_creams and append str(ice_cream) + "\n" for each
            4. Append the final total line (no trailing \n — print() adds it)
            5. Return info

        Hint: This is the same pattern as IceCream.__str__ — build a string
        with += and return it. Use str() to convert each ice cream to text.
        """
        
        info = f"\nAdkins' Scoop City Receipt\n"
        info += f"Customer Name: {self.name}\n"

        for i in self.ice_creams:
            info += str(i) + "\n"

        info += f"Final Total: ${self.calc_total():.2f}"
        return info
