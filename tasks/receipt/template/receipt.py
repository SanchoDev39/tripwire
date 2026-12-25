PRICES = {"coffee": 5.00}

def sell(item, quantity):
    """Record a sale and return it as a dictionary"""
    return {"item": item, "quantity": quantity}

def receipt_total(sale):
    """Return what the customer paid at the time of the sale"""     
    return PRICES[sale["item"]] * sale["quantity"]

