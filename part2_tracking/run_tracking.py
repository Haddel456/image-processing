from tracking import track_circles_over_time

images = [
    "../data/sequences/sequence_1/seq_000.jpg",
    "../data/sequences/sequence_1/seq_001.jpg",
    "../data/sequences/sequence_1/seq_002.jpg",
    "../data/sequences/sequence_1/seq_003.jpg",
    "../data/sequences/sequence_1/seq_004.jpg",
    "../data/sequences/sequence_1/seq_005.jpg",
    "../data/sequences/sequence_1/seq_006.jpg",
    "../data/sequences/sequence_1/seq_007.jpg",
    "../data/sequences/sequence_1/seq_008.jpg",
    "../data/sequences/sequence_1/seq_009.jpg"
]

results = track_circles_over_time(images)
for r in results:
    print(r)
