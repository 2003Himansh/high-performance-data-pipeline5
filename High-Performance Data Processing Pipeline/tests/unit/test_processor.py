import pytest
from src.services.processor import HighPerformanceProcessor


@pytest.mark.asyncio
async def test_concurrent_processing():

    processor = HighPerformanceProcessor()

    data = [1, 2, 3]

    result = await processor.process_concurrently(data)

    assert len(result) == 3