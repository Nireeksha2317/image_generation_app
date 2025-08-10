from diffusers import StableDiffusionPipeline
import torch

# Load the model only once (as a global variable)
def get_pipeline():
    if not hasattr(get_pipeline, "pipe"):
        get_pipeline.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
        )
        device = "cuda" if torch.cuda.is_available() else "cpu"
        get_pipeline.pipe = get_pipeline.pipe.to(device)
    return get_pipeline.pipe

def generate_image(prompt, output_path="output.png", seed=None, guidance_scale=7.5, num_inference_steps=50):
    if not prompt or not isinstance(prompt, str):
        raise ValueError("Prompt must be a non-empty string.")
    pipe = get_pipeline()
    generator = torch.Generator(device=pipe.device)
    if seed is not None:
        generator.manual_seed(seed)
    print("Generating image, please wait...")
    try:
        image = pipe(
            prompt,
            guidance_scale=guidance_scale,
            num_inference_steps=num_inference_steps,
            generator=generator if seed is not None else None
        ).images[0]
        image.save(output_path)
        print(f"Image saved to {output_path}")
        return output_path
    except Exception as e:
        print(f"Image generation failed: {e}")
        return None