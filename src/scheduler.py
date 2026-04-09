import time
from src.etl_pipeline import run_pipeline
from src.reporter import generate_report

def start():
    while True:
        print("\n🚀 Running Pipeline...\n")
        run_pipeline()
        generate_report()
        time.sleep(3600)  # every 1 hour