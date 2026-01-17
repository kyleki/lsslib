import os
import re
from collections import defaultdict

def format_range_group(numbers):
    """
    Analyzes a list of numbers to find strides or gaps.
    Returns strings like '0-15x5' or '1-3,5-7'.
    """
    if not numbers:
        return ""
    if len(numbers) == 1:
        return str(numbers[0])

    numbers = sorted(list(set(numbers)))

    # Check for a perfect stride across the whole list
    if len(numbers) > 1:
        stride = numbers[1] - numbers[0]
        is_perfect_stride = all(
            (numbers[i] - numbers[i-1] == stride)
            for i in range(1, len(numbers))
        )

        if is_perfect_stride:
            if stride == 1:
                return f"{numbers[0]}-{numbers[-1]}"
            return f"{numbers[0]}-{numbers[-1]}x{stride}"

    # Fallback for irregular gaps
    ranges = []
    curr_start = numbers[0]
    for i in range(1, len(numbers)):
        if numbers[i] != numbers[i-1] + 1:
            if curr_start == numbers[i-1]:
                ranges.append(str(curr_start))
            else:
                ranges.append(f"{curr_start}-{numbers[i-1]}")
            curr_start = numbers[i]

    if curr_start == numbers[-1]:
        ranges.append(str(curr_start))
    else:
        ranges.append(f"{curr_start}-{numbers[-1]}")

    return ",".join(ranges)

def list_sequences(directory="."):
    """Groups files into: basename.range[xstride]#[padding].ext"""
    try:
        files = os.listdir(directory)
    except (FileNotFoundError, PermissionError) as e:
        raise e

    pattern = re.compile(r"^(.*?)(?P<frame>\d+)(\.[^.]+)$")

    # We now store a tuple of (prefix, extension, is_padded, padding_length)
    groups = defaultdict(list)
    standalone = []

    for f in sorted(files):
        match = pattern.match(f)
        if match:
            prefix, frame_str, ext = match.groups()

            # A frame is considered padded if it has a leading zero
            # OR if all frames in the set share a fixed width > 1.
            is_padded = frame_str.startswith('0') and len(frame_str) > 1
            padding_val = len(frame_str)

            # We group non-padded files together (is_padded=False)
            # and padded files by their specific width.
            group_key = (prefix, ext, is_padded, padding_val if is_padded else 0)
            groups[group_key].append(int(frame_str))
        else:
            standalone.append(f)

    output = []
    for (prefix, extension, is_padded, padding), frames in groups.items():
        if len(frames) == 1:
            # Single file: use actual frame string to preserve original look
            # If it's 0-padded, we need to zfill it.
            frame_str = str(frames[0]).zfill(padding) if is_padded else str(frames[0])
            output.append(f"{prefix}{frame_str}{extension}")
        else:
            range_str = format_range_group(frames)
            padding_str = str(padding) if is_padded else ""
            output.append(f"{prefix}{range_str}#{padding_str}{extension}")

    return sorted(output + standalone)