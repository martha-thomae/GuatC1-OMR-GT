from pathlib import Path

input_dir = Path("subtokenized-samples")
output_dirsem = Path("merged-samples/semantic")
output_dirmns = Path("merged-samples/mens")

for folder in input_dir.iterdir():
	if folder.is_dir():
		for file in folder.iterdir():
			if file.is_file() and file.suffix == ".lmx":
				with file.open("r", encoding="utf-8") as infile:
					inlines = infile.readlines()

				# Generation of semantic and mens strings to be saved in individual text files
				# (on their own directories)
				outcontent = ""
				for line in inlines:
					line_subtokens = line.split(" ")
					token = "".join(line_subtokens)
					outcontent = outcontent + token

				# --------------- #
				# STORE MENS FILE #
				# --------------- #

				ofile_mns = output_dirmns / f"{file.relative_to(input_dir)}"
				ofile_mns = ofile_mns.with_suffix(".txt")

				ofile_mns.parent.mkdir(parents=True, exist_ok=True)

				with ofile_mns.open("w", encoding="utf-8") as outfile:
					outfile.write(outcontent)

				# ------------------------------------- #
				# EDIT AND STORE SEMANTIC FILE (*smens) #
				# ------------------------------------- #

				# Record dots according to **kern (with '.'):
				# replace the **mens dot (:) with the **kern one (.)
				outcontent = outcontent.replace(":", ".")
				# Record beams according to **kern: 
				# replace opening and closing parentheses for L and J
				outcontent = outcontent.replace("(", "L")
				outcontent = outcontent.replace(")", "J")
				# Fix mensuration signs affected by the previous change
				outcontent = outcontent.replace("*metLCJ", "*met(C)")
				outcontent = outcontent.replace("*metLOJ", "*met(O)")
				outcontent = outcontent.replace("*metLC.J", "*met(C.)")
				outcontent = outcontent.replace("*metLO.J", "*met(O.)")
				outcontent = outcontent.replace("*metLC|J", "*met(C|)")
				outcontent = outcontent.replace("*metLC|32J", "*met(C|32)")
				outcontent = outcontent.replace("*metLC|3/2J", "*met(C|3/2)")
				outcontent = outcontent.replace("*metLC3J", "*met(C3)")
				
				ofile_sem = output_dirsem / f"{file.relative_to(input_dir)}"
				ofile_sem = ofile_sem.with_suffix(".txt")

				ofile_sem.parent.mkdir(parents=True, exist_ok=True)

				with ofile_sem.open("w", encoding="utf-8") as outfile:
					outfile.write(outcontent)
