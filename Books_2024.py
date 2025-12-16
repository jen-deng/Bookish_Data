# Data Visualisation Practice Using Pandas, NumPy, and Matplotlib
## Analysing Personal Reading History 2024

import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

# Reading a CSV file using Pandas
df = pd.read_csv("Reads24.csv")

# Non-fiction books I read in 2024
nonfic = df[df["Fic_Nfic"] == "Non-fiction"]
print("\nNon-fiction Books I Read in 2024:\n")
print(nonfic["Title"])
nf_l = len(nonfic["Title"])
print("\nTotal number of non-fiction books:", nf_l)

# Fiction books I read in 2024
fic = df[df["Fic_Nfic"] == "Fiction"]
print("\nFiction Books I Read in 2024:\n")
print(fic["Title"])
f_l = len(fic["Title"])
print("\nTotal number of fiction books:", f_l)

# Creating a Pie Chart Showing Fiction & Non-fiction Reads
nfgenre = ["Non-fiction", "Fiction"]
data = [nf_l, f_l]

#fig = plt.figure(figsize=(10, 7))
#plt.pie(data, labels=nfgenre)
#plt.title('Proportion of Fiction and Non-Fiction Reads in 2024')
#plt.legend()
#plt.show()

# Creating a Pie Chart Showing Fiction Reads by Genre
mystery = df[df["Genre"] == "Mystery"]
mys_l = len(mystery["Title"])

historical = df[df["Genre"] == "Historical"]
his_l = len(historical["Title"])

domestic = df[df["Genre"] == "Domestic"]
dom_l = len(domestic["Title"])

political = df[df["Genre"] == "Political"]
pol_l = len(political["Title"])

fantasy = df[df["Genre"] == "Fantasy"]
fan_l = len(fantasy["Title"])

comedy = df[df["Genre"] == "Comedy"]
com_l = len(comedy["Title"])

sophical = df[df["Genre"] == "Philosophical"]
phi_l = len(sophical["Title"])

autobio = df[df["Genre"] == "Autobiography"]
bio_l = len(autobio["Title"])

slicelife = df[df["Genre"] == "Slice-of-Life"]
sli_l = len(slicelife['Title'])

scifi = df[df["Genre"] == "Sci-Fi"]
sci_l = len(scifi['Title'])

novella = df[df["Genre"] == "Novella"]
nov_l = len(novella['Title'])

thriller = df[df["Genre"] == "Thriller"]
thr_l = len(thriller['Title'])

romance = df[df["Genre"] == "Romance"]
rom_l = len(romance['Title'])

gen_data = np.array([mys_l, his_l, dom_l, pol_l, fan_l, com_l, phi_l, bio_l, sli_l, sci_l, nov_l, thr_l, rom_l])
genres = ["Mystery", "Historical", "Domestic", "Political", "Fantasy", "Comedy", "Philosophical", "Autobiography", "Slice-of-Life", "Sci-Fi", "Novella", "Thriller", "Romance"]
g_colors = ["#A6CEE3", "#1F78B4", "#B2DF8A", "#33A02C", "#E1B6FF", "#E31A1C", "#FDBF6F", "#FF7F00", "#CAB2D6", "#6A3D9A", "#FFFF99", "#B15928", "#FFB6C1"]
plt.figure(figsize=(8, 8)) 
plt.pie(gen_data, labels = genres, colors = g_colors, shadow = True)
plt.title("Fiction Reads by Genre (2024)")
plt.show()