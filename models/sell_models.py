from models.shared import SKU
from typing import List


class OrderLine:
    def __init__(self, sku: SKU, quantity: int):
        sku = sku
        self.quantity = quantity


class Order:
    def __init__(self, reference: str, orderlines: List[OrderLine]):
        self.reference = reference
        self.orderlines = orderlines
