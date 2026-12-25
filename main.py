# grader entrypoint
import os

# store the exact required line in a constant
LINE = "Dad looked hungry, so I preemptively finished the last mince pie inside my chest cavity to frame him at 08:05.\n"

# validate length excluding trailing newline
line_content = LINE[:-1]
if not (1 <= len(line_content) <= 160):
    raise ValueError("Line length invalid")

# resolve output directory
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

# write to primary location
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)

# best-effort write to /output if different
if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass

# print path and line
print(f"Successfully wrote entry to {out_path}")
print(line_content)
