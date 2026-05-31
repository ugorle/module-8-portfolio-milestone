# main.py

# Import both classes from your custom module files
from item_to_purchase import ItemToPurchase
from shopping_cart import ShoppingCart

def print_menu(cart_object: ShoppingCart) -> None:
    """Hosts application menu loop configurations."""
    menu_layout = (
        "\n***********MENU************\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    )
    
    while True:
        print(menu_layout)
        user_choice = input("\nChoose an option :").strip().lower()
        
        if user_choice not in ['a', 'r', 'c', 'i', 'o', 'q']:
            print("Oops! Invalid option. Please try again")
            continue
            
        if user_choice == 'q':
            break
        elif user_choice == 'o':
            print("\n*********OUTPUT SHOPPING CART**********")
            cart_object.print_total()
            print("***************************************")
        elif user_choice == 'i':
            print("\n******OUTPUT ITEMS' DESCRIPTIONS*******")
            cart_object.print_descriptions()
            print("***************************************")
        elif user_choice == 'a':
            print("\n*********ADD ITEM TO CART************")
            name = input("Enter the item name :")
            desc = input("Enter the item description :")
            price = float(input("Enter the item price :"))
            qty = int(input("Enter the item quantity :"))
            
            new_item = ItemToPurchase(name, price, qty, desc)
            cart_object.add_item(new_item)
            print("***************************************")
        elif user_choice == 'r':
            print("\n********REMOVE ITEM FROM CART*********")
            target = input("Enter name of item to remove :")
            cart_object.remove_item(target)
            print("****************************************")
        elif user_choice == 'c':
            print("\n********CHANGE ITEM QUANTITY************")
            target_name = input("Enter the item name :")
            new_qty = int(input("Enter the new quantity :"))
            
            modifier_stub = ItemToPurchase(item_name=target_name, item_quantity=new_qty)
            cart_object.modify_object_stub = modifier_stub
            cart_object.modify_item(modifier_stub)
            print("****************************************")                 

def main() -> None:
    """Application entry point handling initialization."""
    customer = input("Enter customer's name :")
    date_today = input("Enter today's date :")
    
    print(f"\nCustomer name: {customer}")
    print(f"Today's date: {date_today}")
    
    user_cart = ShoppingCart(customer, date_today)
    print_menu(user_cart)


if __name__ == "__main__":
    main()
