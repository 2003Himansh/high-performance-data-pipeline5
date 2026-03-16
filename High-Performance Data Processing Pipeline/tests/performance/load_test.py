import asyncio
import time
from src.services.processor import HighPerformanceProcessor


async def run_test():

    processor = HighPerformanceProcessor()

    data = list(range(100))

    start = time.time()

    await processor.process_concurrently(data)

    end = time.time()

    print("Processing time:", end - start)


asyncio.run(run_test())