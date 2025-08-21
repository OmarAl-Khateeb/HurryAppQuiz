def find_missing_ranges(frames: list[int]) -> dict:
    frame_set = set(frames)
    min_val = frames[0]
    max_val = frames[0]
    
    for f in frames[1:]:
        if f < min_val:
            min_val = f
        if f > max_val:
            max_val = f

    gaps = []
    missing_count = 0
    longest_gap = None

    i = min_val
    while i <= max_val:
        if i not in frame_set:
            start = i
            while i <= max_val and i not in frame_set:
                i += 1

            end = i - 1

            gap_size = end - start + 1
            missing_count += gap_size
            gaps.append([start, end])

            if not longest_gap or gap_size > (longest_gap[1] - longest_gap[0] + 1):
                longest_gap = [start, end]
        i += 1

    return {"gaps": gaps, "longest_gap": longest_gap, "missing_count": missing_count}

frames = [1, 2, 3, 5, 6, 10, 11, 16]
print(find_missing_ranges(frames))
