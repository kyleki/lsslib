import os
import re
from collections import defaultdict
from typing import List, Dict, Tuple, Union, Pattern

def format_range_group(numbers: List[int]) -> str:
    """
    Analyzes a list of numbers to find strides or gaps.
    Returns strings like '0-15x5' or '1-3,5-7'.
    """
    if not numbers:
        return ""
    if len(numbers) == 1:
        return str(numbers[0])

    # Ensure unique, sorted integers
    sorted_nums: List[int] = sorted(list(set(numbers)))

    # Stride Detection
    if len(sorted_nums) > 1:
        stride: int = sorted_nums[1] - sorted_nums[0]
        is_perfect_stride: bool = all(
            (sorted_nums[i] - sorted_nums[i-1] == stride)
            for i in range(1, len(sorted_nums))
        )

        if is_perfect_stride:
            if stride == 1:
                return f"{sorted_nums[0]}-{sorted_nums[-1]}"
            return f"{sorted_nums[0]}-{sorted_nums[-1]}x{stride}"

    # Fallback for irregular gaps
    ranges: List[str] = []
    curr_start: int = sorted_nums[0]
    for i in range(1, len(sorted_nums)):
        if sorted_nums[i] != sorted_nums[i-1] + 1:
            if curr_start == sorted_nums[i-1]:
                ranges.append(str(curr_start))
            else:
                ranges.append(f"{curr_start}-{sorted_nums[i-1]}")
            curr_start = sorted_nums[i]

    if curr_start == sorted_nums[-1]:
        ranges.append(str(curr_start))
    else:
        ranges.append(f"{curr_start}-{sorted_nums[-1]}")

    return ",".join(ranges)

def list_sequences(paths: Union[str, List[str]] = ".") -> Dict[str, List[str]]:
    """
    Groups files into sequences for one or more directories.
    Returns: { path_name: [list_of_formatted_files] }
    """
    # Normalize input to a list
    path_list: List[str] = [paths] if isinstance(paths, str) else paths

    results: Dict[str, List[str]] = {}
    pattern: Pattern = re.compile(r"^(.*?)(?P<frame>\d+)(\.[^.]+)$")

    for path in path_list:
        try:
            files: List[str] = os.listdir(path)
            # Key: (prefix, extension, is_padded, padding_val)
            groups: Dict[Tuple[str, str, bool, int], List[int]] = defaultdict(list)
            standalone: List[str] = []

            for f in sorted(files):
                match = pattern.match(f)
                if match:
                    prefix, frame_str, ext = match.groups()
                    is_padded: bool = frame_str.startswith('0') and len(frame_str) > 1
                    padding_val: int = len(frame_str)

                    # Group non-padded files (is_padded=False) together
                    group_key = (prefix, ext, is_padded, padding_val if is_padded else 0)
                    groups[group_key].append(int(frame_str))
                else:
                    standalone.append(f)

            path_output: List[str] = []
            for (prefix, extension, is_padded, padding), frames in groups.items():
                if len(frames) == 1:
                    f_val: int = frames[0]
                    f_str: str = str(f_val).zfill(padding) if is_padded else str(f_val)
                    path_output.append(f"{prefix}{f_str}{extension}")
                else:
                    range_str: str = format_range_group(frames)
                    padding_str: str = str(padding) if is_padded else ""
                    path_output.append(f"{prefix}{range_str}#{padding_str}{extension}")

            results[path] = sorted(path_output + standalone)

        except (FileNotFoundError, PermissionError) as e:
            results[path] = [f"Error: {e}"]

    return results