import pandas as pd

class DataLoader:
    def __init__(self, path):
        self.path = path
    
    def load_products(self):
        return pd.read_csv(f"{self.path}/products.csv")
    
    def load_orders(self):
        return pd.read_csv(f"{self.path}/orders.csv")
    
    def load_order_products(self, eval_set="prior"):
        return pd.read_csv(f"{self.path}/order_products__{eval_set}.csv")