from models.stock_models import Batch
from models.shared import SKU

def test_stock_service_increases_stock(stock_service, batch=Batch("batch-001", SKU(13, "SMALL-TABLE"), 5)):
    current_stock = stock_service.get_stock(batch.sku)

    stock_service.purchase(batch)

    new_stock = stock_service.get_stock(batch.sku)

    assert new_stock == current_stock + 5

def test_stock_service_gets_zero_stock_for_unknown_sku(stock_service, sku=SKU(99999802131, "UNKNOWN-SKU")):
    stock = stock_service.get_stock(sku)

    assert stock == 0