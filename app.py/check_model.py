import json
from pathlib import Path

model_path = Path("student_performance_model.json")

data = json.loads(
    model_path.read_text(encoding="utf-8")
)

print("FEATURES:")
print(data["features"])

print("\nNUMBER OF TREES:")
print(len(data["trees"]))

print("\nFIRST TREE STRUCTURE:")

first_tree = data["trees"][0]

print("Tree type:", type(first_tree))

if isinstance(first_tree, dict):
    print("Tree keys:", list(first_tree.keys()))

    for key, value in first_tree.items():
        if isinstance(value, list):
            print(key, "Length:", len(value))
            print(key, "First 5 values:", value[:5])
        else:
            print(key, ":", value)
else:
    print(first_tree)

