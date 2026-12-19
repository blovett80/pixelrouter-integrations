# Pixel Router image integrations

Generate a single image from a text prompt in Pipecat, LangChain.js, Qwen-Agent or the OpenClaw gateway used by ClawX. Choose Auto or supply a Pixel Router model ID where supported. These independent adapters are maintained by Pixel Router.

[Browse the integration guides](https://pixelrouter.ai/integrations) to copy setup instructions for your coding agent or run the examples yourself.

## Get started

1. Create a **sandbox** key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard?mode=sandbox&tab=keys) and [add simulated funds](https://pixelrouter.ai/dashboard?mode=sandbox&tab=credits).
2. Set `PIXELROUTER_API_KEY` in the server or gateway environment. Keep it out of client code and tool arguments.
3. Choose one integration below. Follow its guide for a first call with the saved sandbox sample.

| Integration | What you receive | Package |
| --- | --- | --- |
| [Pipecat](pipecat/README.md) | RGB image frame | [Download](https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.0/pixelrouter_pipecat-0.1.0-py3-none-any.whl) |
| [LangChain.js](langchain/README.md) | Temporary URL and job ID | [npm · langchain-pixelrouter-images](https://www.npmjs.com/package/langchain-pixelrouter-images/v/0.1.0) |
| [Qwen-Agent](qwen/README.md) | Local image file | [Download](https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.1/pixelrouter_qwen-0.1.1-py3-none-any.whl) |
| [ClawX / OpenClaw](clawx/README.md) | Image buffer | [npm · clawx-pixelrouter](https://www.npmjs.com/package/clawx-pixelrouter/v/0.1.0) |

## Live generation

Use a live key and set `PIXELROUTER_MAX_USD` to a positive per-image maximum such as `0.10`. Set a separate spending limit on the key to cap repeated agent calls. A new invocation can create a new charge. Check activity before retrying an interrupted job. Prompts may reach an upstream provider. Keep signed URLs private.

## Verify a release

Download the desired file and [SHA256SUMS](https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.0/SHA256SUMS). Compare its entry with `shasum -a 256 FILE`. Each adapter includes offline tests and its own usage guide. The gateway plugin uses the OpenClaw provider interface. ClawX desktop installation has not been verified.

[Pixel Router documentation](https://pixelrouter.ai/docs) · [Report an issue](https://github.com/blovett80/pixelrouter-integrations/issues) · [MIT license](LICENSE)
