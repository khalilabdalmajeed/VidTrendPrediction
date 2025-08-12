from typing import List, Tuple
import math

def parse_hms(hms: str) -> int:
    """Return total seconds for 'HH:MM:SS'."""
    parts = [int(p) for p in hms.split(':')]
    if len(parts) != 3:
        raise ValueError("Format must be HH:MM:SS")
    h, m, s = parts
    return h*3600 + m*60 + s

def fmt_hms(seconds: int) -> str:
    """Format seconds as 'H:MM:SS'."""
    h = seconds // 3600
    rem = seconds % 3600
    m = rem // 60
    s = rem % 60
    return f"{h}:{m:02d}:{s:02d}"

def predict_next(durations: List[str]) -> Tuple[str, str]:
    """
    Given a list of at least 3 durations as 'HH:MM:SS',
    returns a tuple (doubling_prediction, trend_prediction) as 'H:MM:SS'.
    - doubling_prediction: 2 * last_duration
    - trend_prediction: last_duration * avg_ratio where avg_ratio is mean of
      consecutive ratios (t2/t1, t3/t2, ...)
    """
    if len(durations) < 3:
        raise ValueError("Need at least 3 durations to predict the next one.")
    secs = [parse_hms(d) for d in durations]
    last = secs[-1]

    # Doubling prediction
    double_secs = last * 2

    # Trend prediction via average ratio of consecutive terms
    ratios = []
    for a, b in zip(secs, secs[1:]):
        if a == 0:
            raise ValueError("Zero-length duration encountered.")
        ratios.append(b / a)
    avg_ratio = sum(ratios) / len(ratios)
    trend_secs = int(round(last * avg_ratio))

    return fmt_hms(int(double_secs)), fmt_hms(trend_secs)

# Example usage with the three given videos:
videos = ["2:04:55", "4:06:53", "8:11:08"]
doubling, trend = predict_next(videos)
print("Doubling prediction:", doubling)  # -> 16:22:16
print("Trend prediction:", trend)        # -> 16:13:51