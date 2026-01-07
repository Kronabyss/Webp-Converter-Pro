# Universal Image Converter

A modern, user-friendly desktop application to convert images between various formats. Built with Python and CustomTkinter.

## Features

-   **Modern GUI**: Clean and intuitive interface using `customtkinter`.
-   **Multi-Format Support**: Convert images to **WEBP, PNG, JPG, BMP, TIFF, or ICO**.
-   **Batch Conversion**: Convert single images or entire folders at once.
-   **Quality Control**: Adjustable compression quality slider (1-100) for WebP and JPEG.
-   **Custom Output**: Choose where to save your converted files.
-   **Smart Processing**: Automatically handles alpha channel conversion for formats like JPG and BMP.
-   **Threaded Processing**: UI remains responsive during large batch conversions.

## Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone <your-repo-url>
    cd webp-converter
    ```

2.  **Install dependencies**:
    Make sure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### GUI Application (Recommended)

Run the main application script:

```bash
python gui.py
```

1.  **Select Images**: Click "Choose File(s)" for specific images or "Choose Folder" to batch convert a directory.
2.  **Choose Target Format**: Select your desired output format (e.g., WEBP, PNG, JPG) from the dropdown.
3.  **Adjust Settings**: Set your desired quality (for WebP/JPG) and output directory (optional).
4.  **Convert**: Click "START CONVERSION" and watch the progress.

### Command Line Interface

You can also use the CLI script for quick WebP conversions (Note: CLI currently defaults to WebP):

```bash
# Convert a single file
python converter.py image.png

# Convert a folder
python converter.py ./images/ -o ./output/ -q 90
```

## Requirements

-   Python 3.x
-   Pillow
-   customtkinter
-   darkdetect (dependency of customtkinter)

## License

MIT License
