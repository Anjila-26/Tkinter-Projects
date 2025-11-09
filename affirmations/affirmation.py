import random
from PIL import Image, ImageTk
import tkinter as tk
import os


class AffirmationApp:
    """Daily Affirmation Image Viewer Application"""
    
    def __init__(self, image_folder='day3/images/', scale_ratio=0.14, interval=10000):
        """
        Initialize the Affirmation App
        
        Args:
            image_folder (str): Path to folder containing affirmation images
            scale_ratio (float): Ratio to scale images (0.0 to 1.0)
            interval (int): Time in milliseconds between image changes
        """
        self.image_folder = image_folder
        self.scale_ratio = scale_ratio
        self.interval = interval
        self.all_images = []
        self.current_index = 0
        
        # Create main window
        self.root = tk.Tk()
        self.root.title('Daily Affirmation')
        self.root.resizable(False, False)  # Prevent resizing
        
        # Create image label
        self.image_label = tk.Label(self.root)
        self.image_label.pack()
        
        # Load images
        self.load_images()
        
    def load_images(self):
        """Load all image paths from the image folder"""
        if not os.path.exists(self.image_folder):
            self.show_error(f"Error: Folder '{self.image_folder}' not found.")
            return
        
        for filename in os.listdir(self.image_folder):
            if not filename.startswith('.') and filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                path = os.path.join(self.image_folder, filename)
                self.all_images.append(path)
        
        if not self.all_images:
            self.show_error("Error: No images found in the folder.")
            return
        
        # Shuffle images for random order
        random.shuffle(self.all_images)
        print(f"Loaded {len(self.all_images)} images")
        
    def show_error(self, message):
        """Display error message in the window"""
        error_label = tk.Label(self.root, text=message, fg='red')
        error_label.pack()
        
    def update_image(self):
        """Load and display the next image"""
        if not self.all_images:
            return
        
        try:
            # Get current image path
            image_path = self.all_images[self.current_index]
            print(f"Displaying: {image_path}")
            
            # Open and resize image
            original_image = Image.open(image_path)
            original_width, original_height = original_image.size
            
            new_width = int(original_width * self.scale_ratio)
            new_height = int(original_height * self.scale_ratio)
            
            resized_image = original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Adjust window size to match image size
            self.root.geometry(f'{new_width}x{new_height}')
            
            # Convert to Tkinter image
            tk_image = ImageTk.PhotoImage(resized_image)
            
            # Update label
            self.image_label.config(image=tk_image)
            self.image_label.image = tk_image  
            
            # Move to next image (loop back to start if at end)
            self.current_index = (self.current_index + 1) % len(self.all_images)
            
            # Schedule next update
            self.root.after(self.interval, self.update_image)
            
        except Exception as e:
            print(f"Error loading image: {e}")
            # Try next image if current one fails
            self.current_index = (self.current_index + 1) % len(self.all_images)
            self.root.after(self.interval, self.update_image)
    
    def run(self):
        """Start the application"""
        if self.all_images:
            # Display first image immediately
            self.update_image()
        
        # Start the Tkinter event loop
        self.root.mainloop()


if __name__ == "__main__":
    app = AffirmationApp(
        image_folder='day3/images/',
        scale_ratio=0.14,
        interval=3000  # 10 seconds
    )
    app.run()