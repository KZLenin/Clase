import os
from collections import Counter

final_counts = Counter()

for file in os.listdir("splits"):
    if file.endswith(".out"):
        with open(f"splits/{file}", 'r') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) == 2:
                    usuario, count = parts[0], parts[1]
                    final_counts[usuario] += int(count)

for usuario, count in final_counts.items():
    print(f"{usuario} {count}")