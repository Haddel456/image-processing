from detection import detect_colored_circles

if __name__ == "__main__":
    circles = detect_colored_circles("../data/random_frames/random_000.jpg")
    for c in circles:
        print(c)