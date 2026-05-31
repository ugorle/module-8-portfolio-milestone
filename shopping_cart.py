# shopping_cart.py

# Import the ItemToPurchase class from your first file
from item_to_purchase import ItemToPurchase

class ShoppingCart:
    """Manages collection states, calculations, and interface displays for user carts."""

    def __init__(self, customer_name: str = "none", current_date: str = "January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item_to_purchase: ItemToPurchase) -> None:
        self.cart_items.append(item_to_purchase)
        print("Success: Item has been added to the cart.")

    def remove_item(self, target_name: str) -> None:
        found = False
        for item in self.cart_items:
            if item.item_name.lower() == target_name.lower():
                self.cart_items.remove(item)
                found = True
                break
        if not found:
            print("Warning: Item not found in cart. Nothing removed.")
        else:
            print("Success: Item has been removed from the cart.")


    def modify_item(self, item_to_modify: ItemToPurchase) -> None:
        found = False
        for item in self.cart_items:
            if item.item_name.lower() == item_to_modify.item_name.lower():
                found = True
                if item_to_modify.item_description != "none":
                    item.item_description = item_to_modify.item_description
                if item_to_modify.item_price != 0.0:
                    item.item_price = item_to_modify.item_price
                if item_to_modify.item_quantity != 0:
                    item.item_quantity = item_to_modify.item_quantity
                break
        if not found:
            print("Warning: Item not found in cart. Nothing modified.")
        else:
            print("Success: Item has been modified in the cart.")

    def get_num_items_in_cart(self) -> int:
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self) -> float:
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self) -> None:
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        total_items = self.get_num_items_in_cart()
        print(f"Number of Items: {total_items}\n")
        
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()
                
        cart_total = float(self.get_cost_of_cart())
        print(f"\nTotal: ${cart_total:.2f}")

    def print_descriptions(self) -> None:
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}\n")
        print("Item Descriptions")
        for item in self.cart_items:
            print(f"{item.item_name}: {item.item_description}")
