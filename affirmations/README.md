# Daily Affirmation Viewer

A simple desktop application that displays positive affirmation images at regular intervals. Built with Python and Tkinter, this app helps boost your mood by cycling through uplifting images.

## Features

- Loads all images from the `images/` folder
- Displays each image in a window, scaled to fit
- Changes image automatically every few seconds (default: 3 seconds)
- Shuffles images for random order
- Handles missing or invalid images gracefully

## Getting Started

1. Make sure Python 3 is installed.
2. Install required packages:
   ```bash
   pip install pillow
   ```
3. Place your affirmation images in the `images/` folder (PNG, JPG, GIF, BMP supported).
4. Run the app:
   ```bash
   python affirmation.py
   ```

## Usage

- The app will open a window and start showing images from the folder.
- Images change automatically at the set interval.
- You can adjust the interval and image scaling in the code if needed.

## Project Structure

```
day3/
  affirmation.py
  images/
    image1.png
    image2.jpg
    ...
```

## Author

Anjila

This project is open source and part of the Programiz 30 Days 30 Projects challenge.
