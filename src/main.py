from utils.image_utils import generate_image

def main():
    print("Welcome to the Image Generation App!")
    prompt = input("Enter your image prompt: ").strip()
    if not prompt:
        print("Prompt cannot be empty.")
        return

    output_path = input("Enter output image filename (default: generated_image.png): ").strip()
    if not output_path:
        output_path = "generated_image.png"
    elif not output_path.lower().endswith(".png"):
        output_path += ".png"

    try:
        seed_input = input("Enter a random seed for reproducibility (optional): ").strip()
        seed = int(seed_input) if seed_input else None
    except ValueError:
        print("Invalid seed value. Using random seed.")
        seed = None

    guidance_scale_input = input("Enter guidance scale (default 7.5): ").strip()
    guidance_scale = float(guidance_scale_input) if guidance_scale_input else 7.5

    steps_input = input("Enter number of inference steps (default 50): ").strip()
    num_inference_steps = int(steps_input) if steps_input else 50

    generate_image(
        prompt,
        output_path=output_path,
        seed=seed,
        guidance_scale=guidance_scale,
        num_inference_steps=num_inference_steps
    )

if __name__ == "__main__":
    main()