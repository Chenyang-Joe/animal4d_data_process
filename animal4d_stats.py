import matplotlib.pyplot as plt

txt_file = "/scratch/cx2219/codebase/animal4d_data_process/animal4d_animal_list.txt"

with open(txt_file, "r") as f:
    lines = f.readlines()
    animal_list = [line.strip() for line in lines if line.strip()]

animal_name = []
animal_num = []
for line in animal_list:
    parts = line.split(": ")
    animal_name.append(parts[0])
    animal_num.append(int(parts[1]))

plt.figure(figsize=(12, 6))
plt.bar(animal_name, animal_num)
plt.xticks(rotation=90)
plt.xlabel("Animal Name")
plt.ylabel("Number of Files")
plt.title("Number of Files per Animal in Animal4D Dataset")
plt.tight_layout()
plt.savefig("animal4d_animal_file_counts.png")