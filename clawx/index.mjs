import { definePluginEntry } from "openclaw/plugin-sdk/plugin-entry";
import { pixelRouter, downloadMedia } from "./client.mjs";

export const pluginEntry = definePluginEntry({
  id: "clawx-pixelrouter",
  name: "Pixel Router",
  description: "Generate one image from text using Pixel Router.",
  register(api) {
    api.registerImageGenerationProvider({
      id: "pixelrouter",
      label: "Pixel Router",
      defaultModel: "auto",
      models: ["auto"],
      isConfiguredAsync: async () => Boolean(process.env.PIXELROUTER_API_KEY),
      capabilities: {
        generate: {
          maxCount: 1,
          supportsAspectRatio: true,
          supportsSize: false,
          supportsResolution: false,
        },
        edit: { enabled: false, maxCount: 0, maxInputImages: 0 },
        geometry: { aspectRatios: ["1:1", "16:9", "9:16"] },
      },
      async generateImage(req) {
        if (
          (req.count ?? 1) !== 1 ||
          req.inputImages?.length ||
          req.size ||
          req.resolution
        )
          throw new Error("Use a single text prompt and aspect ratio");
        const deadline = AbortSignal.timeout(Math.min(300000, Math.max(1, Math.trunc(req.timeoutMs ?? 300000))));
        const signal = req.signal ? AbortSignal.any([req.signal, deadline]) : deadline;
        const result = await pixelRouter(undefined, signal).generate({
          type: "image",
          prompt: req.prompt,
          model: req.model || "auto",
          aspect_ratio: req.aspectRatio || "1:1",
        });
        const { buffer, mimeType, ext } = await downloadMedia(
          result.url,
          "image",
          signal,
        );
        return {
          images: [{ buffer, mimeType, fileName: result.id + "." + ext }],
          model: result.model,
        };
      },
    });
  },
});
export default pluginEntry;
