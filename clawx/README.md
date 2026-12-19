# Pixel Router image provider for ClawX

This is an OpenClaw plugin for the gateway used by ClawX. [Download the plugin archive](https://github.com/blovett80/pixelrouter-integrations/releases/download/v0.1.0/clawx-pixelrouter-0.1.0.tgz). Register the local package with that gateway's plugin manager. With the OpenClaw CLI for that same profile, run `openclaw plugins install ./clawx-pixelrouter-0.1.0.tgz` in the download directory, then `openclaw plugins enable clawx-pixelrouter`. Preserve any existing allowlist entries and explicitly allow the plugin if required. Set secrets in the gateway environment and restart it. Select pixelrouter/auto as the image generation model. Request one image of a mountain lake, using 16:9, 9:16 or 1:1. The provider returns one image buffer. Editing, multiple outputs and explicit pixel sizes are unsupported.

Run `node --test test.mjs` with the host SDK installed. The provider entry was exercised against OpenClaw SDK 2026.10.10 using a test registration harness. Installing in the desktop client and verifying its UI remain outstanding.

## Credentials and costs

Create a sandbox key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard). Set PIXELROUTER_API_KEY in the host process using its secret manager. A sandbox key returns a saved sample. It does not render your prompt. Start with the sandbox and an innocuous prompt.

Live keys require a positive PIXELROUTER_MAX_USD value, for example 0.10 for ten cents per output. This is a per-call ceiling. Apply separate account limits and require user confirmation for agents that can call the tool repeatedly. The client requests a quote and submits one job at the quoted price. If the connection drops after submission, check account activity before trying again. A timeout does not cancel the job.

The prompt goes to Pixel Router and may reach an upstream provider. Keep keys out of prompts and client-side code. Treat result URLs as private and temporary. Store downloads securely.

Built by Pixel Router for independent testing. This integration is unaffiliated with the host project. Contact support@pixelrouter.ai.
