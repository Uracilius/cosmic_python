from models.shared import SKU


class Stock:
    def __init__(self, reference: str, sku: SKU, quantity: int):
        self.reference = reference
        sku = sku
        self.quantity = quantity
