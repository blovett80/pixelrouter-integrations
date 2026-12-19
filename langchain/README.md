# Pixel Router for LangChain.js

[Installation guide and example](https://pixelrouter.ai/integrations/langchain)

In a Node 24 ESM project, run `npm install @langchain/core@^1.5 zod@^4 langchain-pixelrouter-images@0.1.0` from your project. Run the following in a server-side module.

```js
import { pixelRouterImage } from "langchain-pixelrouter-images";
const tool = pixelRouterImage({ model: "auto" });
const result = JSON.parse(await tool.invoke({prompt: "A quiet mountain lake", aspect_ratio: "16:9"}));
console.log(result.id, result.model);
```

Use result.url in a private image preview. The tool accepts a prompt and optional aspect_ratio. Run `node --test test.mjs` in the source folder with the peers installed. Tested with @langchain/core 1.5.6.

## Credentials and costs

Create a sandbox key in the [Pixel Router dashboard](https://pixelrouter.ai/dashboard?mode=sandbox&tab=keys) and [add simulated funds](https://pixelrouter.ai/dashboard?mode=sandbox&tab=credits). Set PIXELROUTER_API_KEY in the host process using its secret manager. A sandbox key returns a saved sample. It does not render your prompt. Start with the sandbox and an innocuous prompt.

Live keys require a positive PIXELROUTER_MAX_USD value, for example 0.10 for ten cents per output. This is a per-call ceiling. Apply separate account limits and require user confirmation for agents that can call the tool repeatedly. The client requests a quote and submits one job at the quoted price. If the connection drops after submission, check account activity before trying again. A timeout does not cancel the job.

The prompt goes to Pixel Router and may reach an upstream provider. Keep keys out of prompts and client-side code. Treat result URLs as private and temporary. Store downloads securely.

Built by Pixel Router for independent testing. This integration is unaffiliated with the host project. Contact support@pixelrouter.ai.
