import os
import argparse
from PIL import Image
from pathlib import Path

def convert_to_webp(input_path, output_dir=None, quality=80):
    """
    Convert an image or a directory of images to WebP format.
    """
    input_path = Path(input_path)
    
    if not input_path.exists():
        print(f"Error: Input path '{input_path}' does not exist.")
        return

    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

    files_to_process = []
    
    if input_path.is_file():
        files_to_process.append(input_path)
    elif input_path.is_dir():
        # Add common image extensions
        extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff']
        for ext in extensions:
            files_to_process.extend(input_path.glob(ext))
            files_to_process.extend(input_path.glob(ext.upper()))

    if not files_to_process:
        print("No images found to convert.")
        return

    print(f"Found {len(files_to_process)} files to convert...")

    for file_path in files_to_process:
        try:
            with Image.open(file_path) as img:
                # Determine output path
                if output_dir:
                    destination = output_dir / (file_path.stem + ".webp")
                else:
                    destination = file_path.parent / (file_path.stem + ".webp")
                
                # Convert and save
                print(f"Converting: {file_path.name} -> {destination.name}")
                img.save(destination, "WEBP", quality=quality)
                
        except Exception as e:
            print(f"Failed to convert {file_path.name}: {e}")

    print("Conversion complete!")

def main():
    parser = argparse.ArgumentParser(description="Convert images to WebP format.")
    parser.add_argument("input", help="Path to input image or directory")
    parser.add_argument("-o", "--output", help="Output directory (optional)", default=None)
    parser.add_argument("-q", "--quality", type=int, default=80, help="WebP quality (0-100), default 80")
    
    args = parser.parse_args()
    
    convert_to_webp(args.input, args.output, args.quality)

if __name__ == "__main__":
    main()
