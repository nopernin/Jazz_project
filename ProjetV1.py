# À installer si ce n'est pas fait : pip install datasets miditok    et   pip install huggingface_hub
# faire  hf auth login
from datasets import load_dataset

# 1. Chargement du dataset depuis Hugging Face
# Cela va télécharger les données et les mettre en cache sur le disque
dataset = load_dataset("jspr/symbolic-jazz-standards")

# 2. Afficher un exemple pour voir ce qu'il y a dedans
# print("Premier exemple :", dataset["train"][0])
print(dataset["train"].features)