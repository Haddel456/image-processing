import numpy as np
import colorsys
import webcolors
import cv2

def detect_unique_colors(hsv_values):
    unique_colors = set()
    for h, s, v in hsv_values:
        unique_colors.add((h // 10 * 10, s // 20 * 20, v // 20 * 20))
    return list(unique_colors)

def find_closest_color(hsv, unique_colors):
    return min(
        unique_colors,
        key=lambda uc: np.linalg.norm(np.array(hsv) - np.array(uc))
    )

def hsv_to_rgb(hsv):
    h, s, v = hsv
    r, g, b = colorsys.hsv_to_rgb(h/360, s/100, v/100)
    return int(r*255), int(g*255), int(b*255)

def colour_name(rgb):
    min_dist = float("inf")
    closest = None
    for name in webcolors.names("css3"):
        r, g, b = webcolors.name_to_rgb(name)
        dist = (r-rgb[0])**2 + (g-rgb[1])**2 + (b-rgb[2])**2
        if dist < min_dist:
            min_dist = dist
            closest = name
    return closest
