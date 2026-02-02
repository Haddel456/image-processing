# Part 1 – Single Image Circle Detection (40%)

## Goal

Detect colored circular objects in a single image under varying lighting and noise conditions.

## Description

This module processes a single image and:

- Detects circular shapes using Hough Transform
- Extracts average color information inside each circle
- Groups similar colors in HSV space
- Assigns human-readable color names
- Limits duplicated detections to reduce noise

## Pipeline

1. Image preprocessing (morphological operations, edge detection, blurring)
2. Circle detection using HoughCircles
3. Color extraction using HSV color space
4. Color grouping to handle gradients and noise
5. Final structured output per detected circle

## Output Format

Each detected circle is returned as:

```json
{
  "x": 123,
  "y": 456,
  "r": 72,
  "color": "lightsalmon"
}
```
