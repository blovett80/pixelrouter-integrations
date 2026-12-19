"""Import this module to register pixelrouter_image with Qwen-Agent."""

import json
from pathlib import Path
from uuid import uuid4

from qwen_agent.llm.schema import ContentItem
from qwen_agent.tools.base import BaseTool, register_tool

from .client import generate_image


@register_tool("pixelrouter_image")
class PixelRouterImage(BaseTool):
    """Generate a persistent local image without exposing credentials to the model."""

    description = "Generate one image from a prompt. Live calls may cost money. Never retry automatically."
    parameters = [
        {
            "name": "prompt",
            "type": "string",
            "description": "Image description",
            "required": True,
        }
    ]

    def call(self, params, **kwargs):
        args = json.loads(params) if isinstance(params, str) else params
        root = Path(self.cfg.get("output_dir", "pixelrouter-images")).resolve()
        root.mkdir(parents=True, exist_ok=True)
        data, _, _ = generate_image(
            args["prompt"],
            model=self.cfg.get("model", "auto"),
            aspect_ratio=self.cfg.get("aspect_ratio", "1:1"),
        )
        ext = (
            "png"
            if data.startswith(b"\x89PNG")
            else "webp"
            if data.startswith(b"RIFF")
            else "jpg"
        )
        dest = root / f"{uuid4().hex}.{ext}"
        dest.write_bytes(data)
        return [ContentItem(image=str(dest))]
