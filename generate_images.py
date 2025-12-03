#!/usr/bin/env python3
"""Generate LEGO manual images using Gemini API."""

import os
import sys
from pathlib import Path
from google import genai
from google.genai import types

# Initialize client
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def generate_image(prompt: str, output_path: str, aspect_ratio: str = "3:4"):
    """Generate a single image from a prompt."""
    print(f"Generating: {output_path}")

    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=[prompt],
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE'],
            image_config=types.ImageConfig(
                aspect_ratio=aspect_ratio,
            ),
        )
    )

    for part in response.parts:
        if part.inline_data:
            image = part.as_image()
            image.save(output_path)
            print(f"  Saved: {output_path}")
            return True
        elif part.text:
            print(f"  Model response: {part.text[:200]}...")

    print(f"  Warning: No image generated for {output_path}")
    return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_images.py <prompt> <output_path> [aspect_ratio]")
        sys.exit(1)

    prompt = sys.argv[1]
    output_path = sys.argv[2]
    aspect_ratio = sys.argv[3] if len(sys.argv) > 3 else "3:4"

    generate_image(prompt, output_path, aspect_ratio)
