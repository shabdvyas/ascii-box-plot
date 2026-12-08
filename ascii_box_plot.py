#!/usr/bin/env python3
"""Draw box-and-whisker (box) plots in the terminal. Stdlib only."""
import sys

def _percentile(sorted_vals, p):
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f, c = int(k), min(int(k) + 1, len(sorted_vals) - 1)
    return sorted_vals[f] + (sorted_vals[c] - sorted_vals[f]) * (k - f)

def box_plot(values, width=50):
    """Draw a horizontal ASCII box plot with five-number summary."""
    if len(values) < 4:
        return "Need at least 4 values for a box plot."
    s = sorted(values)
    lo, q1, med, q3, hi = s[0], _percentile(s, 0.25), _percentile(s, 0.5), _percentile(s, 0.75), s[-1]
    span = (hi - lo) or 1.0
    def pos(v):
        return min(int((v - lo) / span * (width - 1)), width - 1)
    line = [" "] * width
    for i in range(pos(lo), pos(hi) + 1):
        line[i] = "-"
    for i in range(pos(q1), pos(q3) + 1):
        line[i] = "="
    line[pos(lo)] = "|"; line[pos(hi)] = "|"
    line[pos(q1)] = "["; line[pos(q3)] = "]"; line[pos(med)] = "|"
    out = ["".join(line)]
    out.append(f"min={lo:g}  Q1={q1:g}  median={med:g}  Q3={q3:g}  max={hi:g}")
    out.append(f"n={len(values)}  IQR={q3 - q1:g}")
    return "\n".join(out)

DEMO = [55, 62, 68, 71, 74, 76, 78, 80, 83, 85, 88, 91, 95]

def main():
    if "--demo" in sys.argv:
        print("ASCII Box Plot — Exam Scores")
        print(box_plot(DEMO))
        return
    print("ASCII Box Plot")
    raw = input("Enter numbers separated by spaces or commas: ").strip()
    try:
        values = [float(x) for x in raw.replace(",", " ").split()]
    except ValueError:
        print("Error: please enter numbers only."); return
    print(box_plot(values))

if __name__ == "__main__":
    main()
