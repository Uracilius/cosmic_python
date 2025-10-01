from models.sell_models import Order, OrderLine
from models.shared import SKU
from models.stock_models import Batch

def test_allocating_to_batch_reduces_available_quantity():
    batch = Batch("batch-001", SKU(1, "SMALL-TABLE"), 20)
    order_line = OrderLine(SKU(1, "SMALL-TABLE"), 2)
    
    batch.allocate(order_line)
    
    assert batch.available_quantity == 18
    assert order_line.uid in batch._allocations