import os
parts = []
parts.append("I texted the dentist ")
parts.append("'love you'. ")
parts.append("He replied ")
parts.append("with a bill.")
entry = "".join(parts)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
