from color_utils import detect_unique_colors, find_closest_color, hsv_to_rgb, colour_name
import cv2
import numpy as np

def detect_colored_circles(image_path):
    image = cv2.imread(image_path)
    if image is None:
        return []

    hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (20, 20))
    processed = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)
    edges = cv2.Canny(processed, 0, 15)
    blurred = cv2.GaussianBlur(edges, (15, 15), 1)

    circles = cv2.HoughCircles(
        blurred, cv2.HOUGH_GRADIENT,
        dp=1.5, minDist=150,
        param1=100, param2=35,
        minRadius=60, maxRadius=80
    )

    if circles is None:
        return []

    circles = np.uint16(np.around(circles))
    hsv_values = []

    for x, y, r in circles[0]:
        mask = np.zeros(image.shape[:2], dtype=np.uint8)
        cv2.circle(mask, (x, y), r, 255, -1)
        hsv_values.append(tuple(map(int, cv2.mean(hsv_img, mask=mask)[:3])))

    unique_colors = detect_unique_colors(hsv_values)
    color_counter = {}
    results = []

    for (x, y, r), hsv in zip(circles[0], hsv_values):
        closest = find_closest_color(hsv, unique_colors)
        color = colour_name(hsv_to_rgb(closest))

        color_counter.setdefault(color, 0)
        if color_counter[color] < 3:
            color_counter[color] += 1
            results.append({
                "x": int(x),
                "y": int(y),
                "r": int(r),
                "color": color
            })

    return results
