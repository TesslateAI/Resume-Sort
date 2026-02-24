"""
DeepSeek-OCR Resume Extraction via vLLM Docker Container
Converts consolidated PDF to images, sends each page to DeepSeek-OCR,
and saves extracted content.
"""

import fitz  # PyMuPDF
import base64
import time
import json
import sys
import os
from pathlib import Path
from io import BytesIO

try:
    from openai import OpenAI
except ImportError:
    print("Installing openai package...")
    os.system(f"{sys.executable} -m pip install openai")
    from openai import OpenAI


PDF_PATH = r"C:\Users\Smirk\Downloads\Resume Sort\Consolidated Resumes.pdf"
OUTPUT_DIR = r"C:\Users\Smirk\Downloads\Resume Sort\ocr_output"
IMAGES_DIR = r"C:\Users\Smirk\Downloads\Resume Sort\page_images"
VLLM_BASE_URL = "http://localhost:8000/v1"
MODEL_NAME = "deepseek-ai/DeepSeek-OCR"


def pdf_to_images(pdf_path: str, images_dir: str, dpi: int = 200) -> list[str]:
    """Convert each page of the PDF to a PNG image."""
    os.makedirs(images_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    image_paths = []

    print(f"Converting {len(doc)} PDF pages to images (DPI={dpi})...")
    for i, page in enumerate(doc):
        zoom = dpi / 72  # 72 is the default DPI
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        img_path = os.path.join(images_dir, f"page_{i+1:03d}.png")
        pix.save(img_path)
        image_paths.append(img_path)
        if (i + 1) % 10 == 0:
            print(f"  Converted {i+1}/{len(doc)} pages")

    print(f"  Done: {len(doc)} pages converted to images.")
    doc.close()
    return image_paths


def image_to_base64_url(image_path: str) -> str:
    """Convert an image file to a base64 data URL."""
    with open(image_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/png;base64,{data}"


def ocr_page(client: OpenAI, image_path: str, page_num: int) -> str:
    """Send a single page image to DeepSeek-OCR via the vLLM server."""
    base64_url = image_to_base64_url(image_path)

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": base64_url}
                },
                {
                    "type": "text",
                    "text": "Free OCR."
                }
            ]
        }
    ]

    start = time.time()
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            max_tokens=8192,
            temperature=0.0,
            extra_body={
                "skip_special_tokens": False,
                "vllm_xargs": {
                    "ngram_size": 30,
                    "window_size": 90,
                    "whitelist_token_ids": [128821, 128822],
                },
            },
        )
        elapsed = time.time() - start
        text = response.choices[0].message.content
        print(f"  Page {page_num}: OCR complete ({elapsed:.1f}s, {len(text)} chars)")
        return text
    except Exception as e:
        elapsed = time.time() - start
        print(f"  Page {page_num}: ERROR after {elapsed:.1f}s - {e}")
        return f"[ERROR on page {page_num}: {e}]"


def wait_for_server(client: OpenAI, timeout: int = 600):
    """Wait for the vLLM server to be ready."""
    print(f"Waiting for vLLM server at {VLLM_BASE_URL} ...")
    start = time.time()
    while time.time() - start < timeout:
        try:
            models = client.models.list()
            model_ids = [m.id for m in models.data]
            if model_ids:
                print(f"  Server ready! Available models: {model_ids}")
                return True
        except Exception:
            pass
        time.sleep(5)
        elapsed = int(time.time() - start)
        if elapsed % 30 == 0:
            print(f"  Still waiting... ({elapsed}s elapsed)")
    print(f"  Timeout after {timeout}s. Is the vLLM container running?")
    return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Step 1: Convert PDF to images
    image_paths = pdf_to_images(PDF_PATH, IMAGES_DIR)

    # Step 2: Connect to vLLM server
    client = OpenAI(api_key="EMPTY", base_url=VLLM_BASE_URL, timeout=3600)

    if not wait_for_server(client):
        print("Failed to connect to vLLM server. Exiting.")
        sys.exit(1)

    # Step 3: OCR each page
    all_results = []
    print(f"\nStarting OCR on {len(image_paths)} pages...")

    for i, img_path in enumerate(image_paths):
        page_num = i + 1
        text = ocr_page(client, img_path, page_num)
        all_results.append({"page": page_num, "text": text})

        # Save individual page result
        page_file = os.path.join(OUTPUT_DIR, f"page_{page_num:03d}.txt")
        with open(page_file, "w", encoding="utf-8") as f:
            f.write(text)

    # Step 4: Save consolidated output
    consolidated_file = os.path.join(OUTPUT_DIR, "all_resumes_ocr.txt")
    with open(consolidated_file, "w", encoding="utf-8") as f:
        for result in all_results:
            f.write(f"\n{'='*80}\n")
            f.write(f"PAGE {result['page']}\n")
            f.write(f"{'='*80}\n\n")
            f.write(result["text"])
            f.write("\n")

    # Also save as JSON for structured access
    json_file = os.path.join(OUTPUT_DIR, "all_resumes_ocr.json")
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)

    print(f"\nDone! Results saved to:")
    print(f"  Individual pages: {OUTPUT_DIR}/page_XXX.txt")
    print(f"  Consolidated text: {consolidated_file}")
    print(f"  JSON output: {json_file}")


if __name__ == "__main__":
    main()
