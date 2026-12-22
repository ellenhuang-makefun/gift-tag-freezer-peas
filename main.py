import os
parts = []
parts.append("To Grandma: your reading glasses, ")
parts.append("found in the freezer. ")
parts.append("The peas have been reading ")
parts.append("the labels. ")
parts.append("They know everything.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
