# Pixel Router for Qwen-Agent

[Installation guide and example](https://pixelrouter.ai/integrations/qwen)

With Python 3.11+, run `python -m pip install https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.1/pixelrouter_qwen-0.1.1-py3-none-any.whl` or clone [the repository](https://github.com/blovett80/pixelrouter-integrations) and run `python -m pip install .` here. Run `python example.py` from this folder. The tool writes a unique file under images/ and returns a ContentItem pointing to it.

Import pixelrouter_qwen before constructing your Assistant, then include "pixelrouter_image" in function_list. The agent supplies only a prompt. The host can configure model, aspect_ratio and output_dir when constructing the tool directly. Give the process a private writable directory.

Install pytest and run `python -m pytest test_tool.py` offline. Tested with Qwen-Agent 0.0.34.

## Credentials and costs

Create a sandbox key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard?mode=sandbox&tab=keys) and [add simulated funds](https://pixelrouter.ai/dashboard?mode=sandbox&tab=credits). Set PIXELROUTER_API_KEY in the host process using its secret manager. A sandbox key returns a saved sample. It does not render your prompt. Start with the sandbox and an innocuous prompt.

Live keys require a positive PIXELROUTER_MAX_USD value, for example 0.10 for ten cents per output. This is a per-call ceiling. Apply separate account limits and require user confirmation for agents that can call the tool repeatedly. The client requests a quote and submits one job at the quoted price. If the connection drops after submission, check account activity before trying again. A timeout does not cancel the job.

The prompt goes to Pixel Router and may reach an upstream provider. Keep keys out of prompts and client-side code. Treat result URLs as private and temporary. Store downloads securely.

Built by Pixel Router for independent testing. This integration is unaffiliated with the host project. Contact support@pixelrouter.ai.

[Download the example](https://github.com/blovett80/pixelrouter-integrations/raw/refs/tags/v0.1.1/qwen/example.py) if you installed only the wheel.
