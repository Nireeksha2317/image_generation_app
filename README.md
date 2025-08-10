# Image Generation App

Generate images from text prompts using pre-trained Stable Diffusion models.

## Features

- Generate images from any text prompt
- Customizable output filename, seed, guidance scale, and inference steps

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python src/main.py
```

You will be prompted for:
- An image description (prompt)
- Output filename (default: generated_image.png)
- Random seed (optional)
- Guidance scale (default: 7.5)
- Number of inference steps (default: 50)

## Example Prompts

- A magical forest with glowing trees
- A futuristic city skyline at sunset
- A cat wearing sunglasses riding a skateboard

## License

MIT