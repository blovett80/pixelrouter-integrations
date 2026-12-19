from pixelrouter_qwen import PixelRouterImage

tool = PixelRouterImage({"output_dir": "images", "aspect_ratio": "16:9"})
print(tool.call({"prompt": "A quiet mountain lake at dawn"})[0].image)
