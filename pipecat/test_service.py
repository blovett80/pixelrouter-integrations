import asyncio
import json
from io import BytesIO

import pytest
from PIL import Image

from pixelrouter_pipecat import PixelRouterImageService, client
from pipecat.frames.frames import TextFrame, URLImageRawFrame
from pipecat.tests.utils import run_test


def render(tmp_path, monkeypatch):
    async def get_frame():
        service = PixelRouterImageService()
        frames, _ = await run_test(
            service, frames_to_send=[TextFrame("lake")],
            expected_down_frames=[TextFrame, URLImageRawFrame]
        )
        return [frame for frame in frames if isinstance(frame, URLImageRawFrame)]

    (frame,) = asyncio.run(get_frame())
    assert isinstance(frame, URLImageRawFrame)
    assert frame.size == (2, 3)
    assert len(frame.image) == 18


KEY = "pr_test_" + "a" * 48
JOB = "gen_00000000-0000-0000-0000-000000000001"
QUOTE = dict(sandbox=True, model="test/image", type="image", cost_usd=0.04)
DONE = dict(QUOTE, id=JOB, status="completed", output="/media/fixture.png")


def mock_api(monkeypatch, responses):
    monkeypatch.setenv("PIXELROUTER_API_KEY", KEY)
    monkeypatch.setenv("PIXELROUTER_MAX_USD", "0.25")
    calls = []

    def read(host, path, headers, payload=None, timeout=30, **kwargs):
        calls.append(path)
        assert host == "pixelrouter.ai"
        if path.startswith("/media/"):
            assert not headers
            b = BytesIO()
            Image.new("RGB", (2, 3)).save(b, format="PNG")
            return b.getvalue()
        assert headers["Authorization"] == "Bearer " + KEY
        if path == "/v1/generations":
            assert headers["Idempotency-Key"]
            assert json.loads(payload)["max_cost"] == 0.04
        return json.dumps(responses.pop(0)).encode()

    monkeypatch.setattr(client, "_read", read)
    monkeypatch.setattr(client.time, "sleep", lambda _: None)
    return calls


def test_render(monkeypatch, tmp_path):
    calls = mock_api(
        monkeypatch, [QUOTE, QUOTE, dict(id=JOB, status="pending", sandbox=True), DONE]
    )
    render(tmp_path, monkeypatch)
    assert calls == [
        "/v1/quotes",
        "/v1/quotes",
        "/v1/generations",
        "/v1/generations/" + JOB,
        "/media/fixture.png",
    ]


def test_budget(monkeypatch):
    calls = mock_api(monkeypatch, [dict(QUOTE, cost_usd=2)])
    with pytest.raises(ValueError):
        client.generate_image("lake")
    assert calls == ["/v1/quotes"]


def test_uncertain_job(monkeypatch):
    calls = mock_api(monkeypatch, [QUOTE, QUOTE, dict(DONE, id="bad")])
    with pytest.raises(RuntimeError, match="before retrying"):
        client.generate_image("lake")
    assert calls.count("/v1/generations") == 1
