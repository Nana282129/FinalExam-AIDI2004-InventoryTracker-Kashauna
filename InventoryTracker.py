# Final Exam AIDI 2004 - Kashauna

class InventoryTracker:
    def addItem(self, name, quantity):
        print(f"Added {quantity} of {name} to inventory")

    def updateStock(self, item_name, new_quantity):
        """Updates the quantity of an existing inventory item."""
        print(f"Updated {item_name} to quantity {new_quantity}")