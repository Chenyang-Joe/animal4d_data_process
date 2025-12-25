
import zipfile
        

if __name__ == "__main__":
    animal4d_zip_path = "/scratch/cx2219/animal4d/AiM_full.zip"
    print("Start")

    animals = {}
    with zipfile.ZipFile(animal4d_zip_path, 'r') as zip_ref:
        # Get all file names in the zip
        print("Opened zip file")
        file_list = zip_ref.namelist()

        for name in file_list:
            parts = name.split("/")
            # adjust index if needed after inspecting structure
            if len(parts) >= 6:
                animal_name = parts[4]
                if animal_name not in animals.keys():
                    animals[animal_name] = 1
                else:
                    animals[animal_name] += 1
                
    
    # write animals to a text file
    with open("animal4d_animal_list.txt", "w") as f:
        for animal_name in animals.keys():
            f.write(f"{animal_name}: {animals[animal_name]}\n")

