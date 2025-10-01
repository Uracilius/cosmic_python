from models.shared import SKU
from typing import List


class OrderLine:
    def __init__(self, uid: str, sku: SKU, quantity: int):
        self.uid = uid
        self.sku = sku
        self.quantity = quantity


class Order:
    def __init__(self, reference: str, orderlines: List[OrderLine]):
        self.reference = reference
        self.orderlines = orderlines
