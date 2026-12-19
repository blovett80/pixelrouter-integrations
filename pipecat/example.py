import asyncio
from uuid import uuid4

from PIL import Image
from pipecat.frames.frames import TextFrame, URLImageRawFrame
from pipecat.tests.utils import run_test

from pixelrouter_pipecat import PixelRouterImageService


async def main():
    frames, _ = await run_test(
        PixelRouterImageService(aspect_ratio="16:9"),
        frames_to_send=[TextFrame("A mountain lake at dawn")],
        expected_down_frames=[TextFrame, URLImageRawFrame],
    )
    frame = next(f for f in frames if isinstance(f, URLImageRawFrame))
    path = f"lake-{uuid4().hex}.png"
    Image.frombytes("RGB", frame.size, frame.image).save(path)
    print(path)


asyncio.run(main())
