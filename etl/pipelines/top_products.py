from etl.base import Pipeline
from etl.loader import DataLoader
class TopSellingProductsPipeline(Pipeline):
    def __init__(self, loader, n=10):
        self.loader = loader
        self.n = n

    def extract(self):
        products = self.loader.load_products()
        orders = self.loader.load_order_products()
        return products, orders

    def transform(self, data):
        products, orders = data
        top = (orders.groupby("product_id")
                     .size()
                     .reset_index(name="order_count")
                     .sort_values("order_count", ascending=False)
                     .head(self.n))
        return top.merge(products, on="product_id", how="left")

    def load(self, df):
        print(df[["product_id", "product_name", "order_count"]])