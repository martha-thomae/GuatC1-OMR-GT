from pathlib import Path
import json


sem_indir = Path("merged-samples/semantic/")
hummens_indir = Path("merged-samples/mens/")
outdir = Path("original/")

piece_names = [
    "01_Asperges-me",
    "02_Asperges-me",
    "03_Vidi-aquam",
    "04_Vidi-aquam",
    "05_Asperges-me",
    "06_Missa_Morales",
    "07_Missa-Palestrina",
    "08_Missa-Colin",
    "09_Missa-Ceballos",
    "10_Missa-TorresyMartinezBravo",
    "11_Missa-Victoria",
    "12_Missa-Victoria",
    "13_Missa-Serra",
    "14_Missa-Alegre",
    "15_Missa-Ceballos",
    "16_Missa-Bermudez",
    "17_Missa-MatiasDeRivera",
    "18_Christus-natus-est",
    "19_Christus-natus-est",
    "20_Christus-natus-est",
    "21_Surrexit-Dominus-vere",
    "22_Lumen-ad-revelationem",
    "23_Lumen-ad-revelationem",
    "24_Lumen-ad-revelationem",
    "25_Surrexit-Dominus-vere",
    "26_Victimae-Paschali-laudes",
    "27_Tantum-ergo"
]


def change_encoding(keydir, sem_indir, piece_name, list_regions_in_piece):
    # For each piece, retrieve the folder in the 'semantic' directory,
    # and iterate through the folder to get all the sequential encoding .txt files
    for seq_filepath in (sem_indir / piece_name).iterdir():
        # Get two things from the sequentila encoding files:
        # - the filepath's region identifier to move to the right place in the JSON file
        # - the content to include it in the 'semantic' value of the corresponding region in the JSON file
        # Retrieving content
        with seq_filepath.open("r") as f:
            content = f.read()
        # Retrieving region (from filepath name)
        region_id = seq_filepath.stem.split("_Region")[-1]
        # Assigning the semantic content to the corresponding region in the json file
        for elem in list_regions_in_piece:
            if (elem["region_id"] == int(region_id)):
                elem[keydir] = content
    return list_regions_in_piece


# Go through each piece
for piece_name in piece_names:
    # Get the corresponding JSON file of that piece
    json_piece_filepath = outdir / (piece_name+".json")
    with json_piece_filepath.open("r", encoding="utf-8") as jfile:
        json_piece_data = json.load(jfile)
    # and extract the data of json (the list of all region-related data)
    list_regions_in_piece = json_piece_data["regions"]

    list_regions_in_piece = change_encoding("semantic", sem_indir, piece_name, list_regions_in_piece)
    list_regions_in_piece = change_encoding("humdrum-mens", sem_indir, piece_name, list_regions_in_piece)

    # Write the data back to the json file
    with json_piece_filepath.open("w", encoding="utf-8") as jfile:
        json.dump({"regions": list_regions_in_piece}, jfile, indent=4, ensure_ascii=False)
    print(f"{piece_name} - processed")
