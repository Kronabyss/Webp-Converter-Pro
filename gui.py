import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
from pathlib import Path
from PIL import Image
import os
import sys

# Set theme
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("dark-blue")  # Themes: "blue" (standard), "green", "dark-blue"

class UniversalImageConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Universal Image Converter")
        self.geometry("700x650")
        self.minsize(600, 600)
        
        # Data
        self.input_path = None
        self.output_path = None
        self.files_to_process = []
        
        self.setup_ui()

    def setup_ui(self):
        # Configure grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Main Container
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Header
        self.header_label = ctk.CTkLabel(
            self.main_frame, 
            text="Image to WebP Converter", 
            font=("Segoe UI", 28, "bold")
        )
        self.header_label.pack(pady=(30, 10))
        
        self.subtitle_label = ctk.CTkLabel(
            self.main_frame, 
            text="Convert your images efficiently with high quality", 
            font=("Segoe UI", 14),
            text_color="gray"
        )
        self.subtitle_label.pack(pady=(0, 30))

        # --- Input Section ---
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(fill="x", padx=40, pady=10)

        self.section_label_1 = ctk.CTkLabel(
            self.input_frame, 
            text="1. Select Images", 
            font=("Segoe UI", 16, "bold"),
            anchor="w"
        )
        self.section_label_1.pack(fill="x", pady=(0, 10))

        self.btn_frame = ctk.CTkFrame(self.input_frame, fg_color="transparent")
        self.btn_frame.pack(fill="x")

        self.btn_select_file = ctk.CTkButton(
            self.btn_frame, 
            text="Choose File(s)", 
            command=self.select_file,
            width=140,
            height=40,
            font=("Segoe UI", 14)
        )
        self.btn_select_file.pack(side="left", padx=(0, 10))

        self.btn_select_folder = ctk.CTkButton(
            self.btn_frame, 
            text="Choose Folder", 
            command=self.select_folder,
            width=140,
            height=40,
            font=("Segoe UI", 14),
            fg_color="transparent",
            border_width=2,
            text_color=("gray10", "#DCE4EE")
        )
        self.btn_select_folder.pack(side="left")

        self.selected_label = ctk.CTkLabel(
            self.input_frame, 
            text="No files selected", 
            text_color="gray",
            font=("Segoe UI", 12)
        )
        self.selected_label.pack(anchor="w", pady=(10, 0))

        # --- Settings Section ---
        self.settings_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.settings_frame.pack(fill="x", padx=40, pady=20)

        self.section_label_2 = ctk.CTkLabel(
            self.settings_frame, 
            text="2. Settings", 
            font=("Segoe UI", 16, "bold"),
            anchor="w"
        )
        self.section_label_2.pack(fill="x", pady=(0, 10))

        # Format Selection
        self.format_frame = ctk.CTkFrame(self.settings_frame, fg_color="transparent")
        self.format_frame.pack(fill="x", pady=(0, 10))
        
        self.format_label = ctk.CTkLabel(self.format_frame, text="Target Format:", font=("Segoe UI", 14))
        self.format_label.pack(side="left", padx=20)
        
        self.format_var = ctk.StringVar(value="WEBP")
        self.format_dropdown = ctk.CTkOptionMenu(
            self.format_frame,
            values=["WEBP", "PNG", "JPG", "BMP", "TIFF", "ICO"],
            variable=self.format_var,
            width=150
        )
        self.format_dropdown.pack(side="right", padx=20)

        # Quality
        self.quality_frame = ctk.CTkFrame(self.settings_frame)
        self.quality_frame.pack(fill="x", pady=(0, 10))
        
        self.quality_label = ctk.CTkLabel(self.quality_frame, text="Quality: 80%", font=("Segoe UI", 14))
        self.quality_label.pack(side="left", padx=20, pady=10)
        
        self.quality_slider = ctk.CTkSlider(
            self.quality_frame, 
            from_=1, 
            to=100, 
            number_of_steps=99, 
            command=self.update_quality_label
        )
        self.quality_slider.set(80)
        self.quality_slider.pack(side="right", fill="x", expand=True, padx=20, pady=10)

        # Output Path
        self.output_frame_inner = ctk.CTkFrame(self.settings_frame)
        self.output_frame_inner.pack(fill="x")

        self.output_label = ctk.CTkLabel(
            self.output_frame_inner, 
            text="Output: Same as source folder", 
            font=("Segoe UI", 13),
            wraplength=300,
            justify="left"
        )
        self.output_label.pack(side="left", padx=20, pady=10)

        self.btn_change_output = ctk.CTkButton(
            self.output_frame_inner, 
            text="Change Output", 
            command=self.select_output_dir,
            width=120,
            fg_color="transparent",
            border_width=2,
            text_color=("gray10", "#DCE4EE")
        )
        self.btn_change_output.pack(side="right", padx=20, pady=10)


        # --- Action Section ---
        self.action_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.action_frame.pack(fill="x", padx=40, pady=20)

        self.btn_convert = ctk.CTkButton(
            self.action_frame, 
            text="START CONVERSION", 
            command=self.start_conversion, 
            height=50, 
            font=("Segoe UI", 16, "bold"),
            fg_color="#2CC985",
            hover_color="#229C68"
        )
        self.btn_convert.pack(fill="x")

        # --- Progress & Status ---
        self.progress_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.progress_frame.pack(fill="x", padx=40, pady=(0, 20))

        self.progress_bar = ctk.CTkProgressBar(self.progress_frame)
        self.progress_bar.set(0)
        self.progress_bar.pack(fill="x", pady=(0, 10))
        
        self.status_label = ctk.CTkLabel(
            self.progress_frame, 
            text="Ready",
            font=("Segoe UI", 12),
            text_color="gray"
        )
        self.status_label.pack()

    def select_file(self):
        file_paths = filedialog.askopenfilenames(filetypes=[("Images", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff")])
        if file_paths:
            self.input_path = None # Reset folder mode
            self.files_to_process = [Path(p) for p in file_paths]
            count = len(self.files_to_process)
            if count == 1:
                self.selected_label.configure(text=f"Selected: {self.files_to_process[0].name}", text_color=("black", "white"))
            else:
                self.selected_label.configure(text=f"Selected: {count} files", text_color=("black", "white"))
            self.status_label.configure(text=f"Ready to convert {count} files")

    def select_folder(self):
        folder_path = filedialog.askdirectory()
        if folder_path:
            self.input_path = Path(folder_path)
            self.selected_label.configure(text=f"Folder: {self.input_path.name}", text_color=("black", "white"))
            
            # Scan for images
            extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff']
            self.files_to_process = []
            for ext in extensions:
                self.files_to_process.extend(self.input_path.glob(ext))
                self.files_to_process.extend(self.input_path.glob(ext.upper()))
            
            self.status_label.configure(text=f"Found {len(self.files_to_process)} images in folder")

    def select_output_dir(self):
        folder_path = filedialog.askdirectory()
        if folder_path:
            self.output_path = Path(folder_path)
            self.output_label.configure(text=f"Output: {self.output_path.name}")

    def update_quality_label(self, value):
        self.quality_label.configure(text=f"Quality: {int(value)}%")

    def start_conversion(self):
        if not self.files_to_process:
            messagebox.showwarning("Warning", "Please select files or a folder first.")
            return

        # Get values in main thread
        quality = int(self.quality_slider.get())
        target_format = self.format_var.get()

        self.btn_convert.configure(state="disabled", text="CONVERTING...")
        self.progress_bar.set(0)
        
        # Run in separate thread to not freeze UI
        thread = threading.Thread(target=self.convert_process, args=(quality, target_format))
        thread.start()

    def convert_process(self, quality, target_format):
        # Map format to extension and pillow format
        format_map = {
            "WEBP": ("webp", "WEBP"),
            "PNG": ("png", "PNG"),
            "JPG": ("jpg", "JPEG"),
            "BMP": ("bmp", "BMP"),
            "TIFF": ("tiff", "TIFF"),
            "ICO": ("ico", "ICO")
        }
        
        ext, pillow_fmt = format_map.get(target_format, ("webp", "WEBP"))
        
        total_files = len(self.files_to_process)
        converted_count = 0
        errors = 0

        for i, file_path in enumerate(self.files_to_process):
            try:
                # Update status
                self.status_label.configure(text=f"Processing: {file_path.name}")
                
                with Image.open(file_path) as img:
                    # Handle RGBA to RGB conversion for JPG/BMP which don't support alpha
                    if pillow_fmt in ["JPEG", "BMP"] and img.mode in ["RGBA", "P"]:
                        img = img.convert("RGB")
                        
                    if self.output_path:
                        destination = self.output_path / (file_path.stem + "." + ext)
                    else:
                        destination = file_path.parent / (file_path.stem + "." + ext)
                    
                    # Save with quality if applicable
                    if pillow_fmt in ["WEBP", "JPEG"]:
                        img.save(destination, pillow_fmt, quality=quality)
                    else:
                        img.save(destination, pillow_fmt)
                        
                    converted_count += 1
            except Exception as e:
                print(f"Error converting {file_path}: {e}")
                errors += 1
            
            # Update progress
            progress = (i + 1) / total_files
            self.progress_bar.set(progress)

        # Final update
        self.status_label.configure(text=f"Done! Converted: {converted_count}, Errors: {errors}")
        self.btn_convert.configure(state="normal", text="START CONVERSION")
        self.progress_bar.set(1)
        
        # Show success message (using after to be thread safe-ish)
        self.after(0, lambda: messagebox.showinfo("Success", f"Conversion Complete!\n\nSuccessful: {converted_count}\nFailed: {errors}"))

if __name__ == "__main__":
    app = UniversalImageConverterApp()
    app.mainloop()
