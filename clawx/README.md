# Pixel Router image provider for ClawX

[Installation guide and example](https://pixelrouter.ai/integrations/clawx)

Use the OpenClaw CLI for your ClawX gateway profile. Review the plugin before confirming the npm installation and image generation permission.

```sh
openclaw plugins install npm:clawx-pixelrouter@0.1.0 &&
openclaw plugins enable clawx-pixelrouter
```

If OpenClaw requires explicit capability consent, add `--accept-capabilities` to the install command after reviewing the source. Preserve any existing plugin allowlist and add `clawx-pixelrouter` if required. Configure the key in the gateway environment and restart it. Select `pixelrouter/auto` for images. Request one image at 16:9, 9:16 or 1:1. The provider returns one image buffer. Editing, multiple outputs and explicit pixel sizes are unsupported.

With a sandbox key in your shell, try the CLI from a fresh directory.

```sh
openclaw infer image generate --model pixelrouter/auto --aspect-ratio 16:9 --prompt "An alpine trail with orange poppies at sunrise" --output alpine.png
```

Tested the npm installation, provider registration and sandbox output with OpenClaw CLI 2026.10.10. Desktop controls may vary. Run `node --test test.mjs` with the host SDK installed for offline tests.

## Credentials and costs

Create a sandbox key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard?mode=sandbox&tab=keys) and [add simulated funds](https://pixelrouter.ai/dashboard?mode=sandbox&tab=credits). Set PIXELROUTER_API_KEY in the host process using its secret manager. A sandbox key returns a saved sample. It does not render your prompt. Start with the sandbox and an innocuous prompt.

Live keys require a positive PIXELROUTER_MAX_USD value, for example 0.10 for ten cents per output. This is a per-call ceiling. Apply separate account limits and require user confirmation for agents that can call the tool repeatedly. The client requests a quote and submits one job at the quoted price. If the connection drops after submission, check account activity before trying again. A timeout does not cancel the job.

The prompt goes to Pixel Router and may reach an upstream provider. Keep keys out of prompts and client-side code. Treat result URLs as private and temporary. Store downloads securely.

Built by Pixel Router for independent testing. This integration is unaffiliated with the host project. Contact support@pixelrouter.ai.
