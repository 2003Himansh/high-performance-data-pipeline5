from fastapi import FastAPI
from src.services.processor import HighPerformanceProcessor
from src.monitoring.monitor import SystemMonitor

app = FastAPI(title="High Performance Data Processing API")

processor = HighPerformanceProcessor()
monitor = SystemMonitor()


@app.get("/")
def home():
    return {"message": "High Performance Data Processing API Running"}


@app.post("/process")
async def process_data(data: list):
    result = await processor.process_concurrently(data)

    return {
        "items_processed": len(result),
        "results": result
    }


@app.get("/metrics")
def get_metrics():
    return monitor.get_system_metrics()