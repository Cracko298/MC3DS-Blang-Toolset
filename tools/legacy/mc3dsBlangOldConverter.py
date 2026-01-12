import json, sys

i_fname = str(sys.argv[1])
t_fname = str(str(i_fname).replace('.json', ''))
o_fname = str(t_fname + '_new.json')

with open(i_fname, "r", encoding="utf-8") as f:
    data = json.load(f)

for index, key in enumerate(data.keys(), start=1):
    data[key]["order"] = index

with open(o_fname, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Legacy Blang Format Restored.")
