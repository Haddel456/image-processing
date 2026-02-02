from part1_detection import detect_colored_circles
import numpy as np

def euclidean_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

def track_circles_over_time(image_paths, threshold=30):
    tracked = {}
    next_id = 1
    results = []

    for idx, path in enumerate(image_paths):
        detected = detect_colored_circles(path)
        current = {}

        for c in detected:
            matched = False
            for cid, prev in tracked.items():
                if euclidean_distance((c["x"], c["y"]), (prev["x"], prev["y"])) < threshold:
                    current[cid] = c
                    matched = True
                    break

            if not matched:
                current[next_id] = c
                next_id += 1

        tracked = current
        for cid, c in tracked.items():
            results.append({
                "frame": idx,
                "id": cid,
                **c
            })

    return results
