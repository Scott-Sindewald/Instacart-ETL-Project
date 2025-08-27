import os
from sqlalchemy import create_engine
from etl.loader import DataLoader
from etl.pipelines.top_products import TopProductsPipeline
from etl.pipelines.reorder_rate import ReorderRatePipeline

def main():
    # Set up shared resources
    loader = DataLoader(data_path="data/")
    engine = create_engine(f"postgresql://{os.environ['DB_USER']}:{os.environ['DB_PASS']}@{os.environ['DB_HOST']}:5432/{os.environ['DB_NAME']}")

    # Instantiate pipelines
    pipelines = [
        TopProductsPipeline(loader, n=10),
        ReorderRatePipeline(loader)
    ]

    # Execute pipelines
    for pipeline in pipelines:
        pipeline.run(engine)

if __name__ == "__main__":
    main()