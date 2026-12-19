import { tool } from "@langchain/core/tools";
import { z } from "zod";
import { pixelRouter } from "./client.mjs";

export function pixelRouterImage({ apiKey, model = "auto" } = {}) {
  return tool(
    async ({ prompt, aspect_ratio }, config) => {
      const {
        url,
        id,
        model: resolved,
      } = await pixelRouter(apiKey, config?.signal).generate({
        type: "image",
        model,
        prompt,
        aspect_ratio,
      });
      return JSON.stringify({ url, id, model: resolved });
    },
    {
      name: "pixelrouter_image",
      description:
        "Generate one image. Live jobs may cost money. Never retry a submitted job automatically.",
      schema: z
        .object({
          prompt: z.string().trim().min(1),
          aspect_ratio: z
            .enum(["1:1", "16:9", "9:16", "4:3", "3:4"])
            .default("1:1"),
        })
        .strict(),
    },
  );
}
