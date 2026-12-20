from langchain.agents import create_agent
from products import PRODUCTS

from dotenv import load_dotenv
load_dotenv()

cart = []

promo_codes = {
    "WELCOME10": 10,
    "TECH15": 15,
    "SAVE20": 20,
    "STUDENT5": 5,
    "ELECTRO25": 25
}


def find_product(product_id: str):
    """this function finds product in cart"""
    product_id = product_id.strip().upper()

    for product in PRODUCTS:
        if product["id"] == product_id:
            return product

    return "Product not found"

def get_cart():
    """this function returns all items and their whole sum of price"""
    total = 0

    for items in cart:
        total += items["quantity"]*items["unit_price"]

    return {
        "items": cart,
        "total": total
    }

def add_to_cart(id: str, quantity: int, unit_price: int):
    """this function adds given item to cart"""
    cart.append({
        "id": id,
        "quantity": quantity,
        "unit_price": unit_price
    })
    return "Item added"


def remove_from_cart(id: str):
    """This function removes given item from cart"""
    for item in cart:
        if item[id] == item:
            cart.remove(item)
            return "Item removed"
    return "item not found"
    


def clear_cart():
    """This function clears whole cart"""
    cart.clear()

    return "Cart cleared"

def apply_promo_codes(code :str):
    """applies the sale"""
    code = code.strip().upper()

    for key, val in promo_codes:
        if code == key:
            return f"sale applied -{val}%"


agent = create_agent(
    model="openai:gpt-6.1-sol",
    tools=[{"type" : "web_search"}, find_product, get_cart, add_to_cart, remove_from_cart, clear_cart],
    system_prompt="you are seller from IT store, act professionaly and be very helpful to all kinds of customers, also use given functions when necessary",
)

history = []

while True:

    user_input = input("user: ")

    if user_input == "exit":
        break

    history.append({"role" : "user", "content" : user_input})
    
    
    result = agent.invoke(
        {"messages": history}
    )

    history.append({"role" : "assistant", "content" : result["messages"][-1].content_blocks[-1]['text']})

    print(result["messages"][-1].content_blocks[-1]['text'])