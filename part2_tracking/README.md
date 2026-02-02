# Part 2 – Tracking Circles Over Time (40%)

## Goal

Track detected circles across a sequence of images and maintain consistent IDs over time.

## Description

This module builds on Part 1 by:

- Running detection on each frame
- Matching detected circles between consecutive frames
- Assigning persistent IDs using spatial consistency
- Recording object movement and appearance over time

## Tracking Logic

- Uses Euclidean distance between circle centers
- A configurable distance threshold determines matching
- New IDs are assigned when no match is found
- Tracking stops when an object is no longer detected

## Output Format

Each record contains:

```json
{
  "frame": 3,
  "id": 2,
  "x": 512,
  "y": 402,
  "r": 74,
  "color": "coral"
}
```
