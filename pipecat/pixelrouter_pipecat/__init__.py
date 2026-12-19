"""A Pipecat text-to-image service backed by Pixel Router."""

import asyncio
import io

from PIL import Image
from pipecat.frames.frames import ErrorFrame, URLImageRawFrame
from pipecat.services.image_service import ImageGenService

from .client import generate_image


class PixelRouterImageService(ImageGenService):
    """Convert incoming text into one RGB image frame per prompt."""

    def __init__(self, *, model="auto", aspect_ratio="1:1", api_key=None, **kwargs):
        super().__init__(**kwargs)
        self._model_id = model
        self._ratio = aspect_ratio
        self._pixelrouter_key = api_key

    def _render(self, prompt):
        data, url, _ = generate_image(
            prompt,
            api_key=self._pixelrouter_key,
            model=self._model_id,
            aspect_ratio=self._ratio,
        )
        with Image.open(io.BytesIO(data)) as image:
            rgb = image.convert("RGB")
            return URLImageRawFrame(
                image=rgb.tobytes(), size=rgb.size, format="RGB", url=url
            )

    async def run_image_gen(self, prompt):
        """Yield a generated image frame or a sanitized error frame."""
        try:
            yield await asyncio.to_thread(self._render, prompt)
        except RuntimeError as exc:
            yield ErrorFrame(error=str(exc))
        except Exception:
            yield ErrorFrame(
                error="Check Pixel Router configuration, spending cap and activity."
            )
