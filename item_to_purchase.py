# item_to_purchase.py

class ItemToPurchase:
    """Represents an individual item configured for purchase."""

    def __init__(self, item_name: str = "none", item_price: float = 0.0, 
                 item_quantity: int = 0, item_description: str = "none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self) -> None:
        """Outputs the structured item breakdown line."""
        total_cost = float(self.item_price * self.item_quantity)
        item_cost = float(self.item_price)
        print(f"{self.item_name} {self.item_quantity} @ ${item_cost:.2f} = ${total_cost:.2f}")
