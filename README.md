# Number Plate Detection 🚗🔍

## Overview
This project implements **Automatic Number Plate Recognition (ANPR)** using computer vision techniques. It detects vehicle license plates from images or video streams and extracts the alphanumeric text using Optical Character Recognition (OCR).

## Features
- Detects number plates in real-time from video or static images.
- Supports multiple regions and plate formats.
- Uses **OpenCV** for image processing and **Tesseract OCR** for text recognition.
- Modular design for easy integration into larger applications.
- Configurable preprocessing steps (grayscale, thresholding, edge detection).

## Tech Stack
- **Python 3.x**
- **OpenCV** – for image processing and plate detection
- **Tesseract OCR** – for text extraction
- **NumPy** – for numerical operations
- **Matplotlib** – for visualization (optional)

## Installation
Clone the repository and install dependencies:

```bash
git clone https://github.com/your-username/numberplate-detection.git
cd numberplate-detection
pip install -r requirements.txt
