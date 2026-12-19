# Pixel Router for Pipecat

[Installation guide and example](https://pixelrouter.ai/integrations/pipecat)

With Python 3.11+, run `python -m pip install https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.0/pixelrouter_pipecat-0.1.0-py3-none-any.whl` or clone [the repository](https://github.com/blovett80/pixelrouter-integrations) and run `python -m pip install .` here. Install pytest for the pipeline example and tests. From this folder run `python example.py` to produce a new PNG in the current directory.

Insert PixelRouterImageService(model="auto", aspect_ratio="16:9") between a prompt source and an image consumer in your Pipecat pipeline. It emits a URLImageRawFrame containing RGB bytes or an ErrorFrame. Send one final, intentional TextFrame per image. Avoid connecting streaming text fragments directly to the service.

Run `python -m pytest test_service.py` offline. Tested with Pipecat 1.19.0.

## Credentials and costs

Create a sandbox key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard?mode=sandbox&tab=keys) and [add simulated funds](https://pixelrouter.ai/dashboard?mode=sandbox&tab=credits). Set PIXELROUTER_API_KEY in the host process using its secret manager. A sandbox key returns a saved sample. It does not render your prompt. Start with the sandbox and an innocuous prompt.

Live keys require a positive PIXELROUTER_MAX_USD value, for example 0.10 for ten cents per output. This is a per-call ceiling. Apply separate account limits and require user confirmation for agents that can call the tool repeatedly. The client requests a quote and submits one job at the quoted price. If the connection drops after submission, check account activity before trying again. A timeout does not cancel the job.

The prompt goes to Pixel Router and may reach an upstream provider. Keep keys out of prompts and client-side code. Treat result URLs as private and temporary. Store downloads securely.

Built by Pixel Router for independent testing. This integration is unaffiliated with the host project. Contact support@pixelrouter.ai.

[Download the example](https://github.com/blovett80/pixelrouter-integrations/raw/refs/tags/v0.1.0/pipecat/example.py) if you installed only the wheel.
