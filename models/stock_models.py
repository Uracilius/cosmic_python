from models.shared import SKU
from typing import Optional
from datetime import date

class Batch:
    def __init__(self, reference: str, sku: SKU, quantity: int, eta: Optional[date],):
        self.reference = reference
        self.sku = sku
        self.quantity = quantity
        self.eta = eta
        self._allocations = set()

    @property
    def available_quantity(self):
        return self.quantity - sum(line.quantity for line in self._allocations)
    
    def can_allocate(self, sku : SKU, quantity : int) -> bool:
        return self.sku == sku and self.available_quantity >= quantity
    
    def allocate(self, sku : SKU, quantity : int, reference: str):
        if self.can_allocate(sku, quantity):
            self._allocations.add(reference)
    
    def deallocate(self, reference: str):
        self._allocations.discard(reference)