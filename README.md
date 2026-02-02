# Image Processing Validation Project

## Overview

This project focuses on validating computer vision algorithms for detecting and tracking circular objects under noisy and changing conditions.  
It is divided into two main parts, following a real-world perception pipeline used in safety-critical systems.

## Project Structure

- **Part 1 – Single Image Detection**  
  Detection and color classification of circular objects in a single image.

- **Part 2 – Temporal Tracking**  
  Tracking detected circles across image sequences and maintaining consistent IDs over time.

Part 2 builds directly on the output of Part 1, simulating how detection quality affects tracking performance in real systems.

## Technologies

- Python
- OpenCV
- NumPy

## Key Concepts

- Computer Vision Validation
- Noise and lighting robustness
- Failure analysis
- Distance-based object tracking

## Why This Project

This project was designed with a validation mindset, focusing not only on detection success, but also on:

- error propagation over time
- robustness under imperfect data
- defining success and failure conditions

These aspects are critical in real-world autonomous and driver-assistance systems.
