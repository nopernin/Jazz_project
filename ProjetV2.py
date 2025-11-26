from datasets import load_dataset
import tqdm
import time

# --- CONFIGURATION ---
DATASET_NAME = "Metacreation/GigaMIDI"
TARGET_GENRES = ["jazz"]  # CHANGEMENT ICI : On ne garde que le Jazz pur

def main():
    print(f"--- DÉMARRAGE DU SCAN JAZZ UNIQUEMENT ---")
    
    # 1. Chargement
    dataset = load_dataset(DATASET_NAME, split="train", streaming=True)

    # 2. Colonnes (Toutes sauf music pour la vitesse)
    all_features = list(dataset.features.keys())
    columns_to_keep = [col for col in all_features if col != 'music']
    dataset = dataset.select_columns(columns_to_keep)

    print(f"Filtre activé sur 'genres_scraped' : {TARGET_GENRES}")
    print("Scan en cours... (Cela peut prendre du temps)")

    jazz_count = 0
    examples = []
    
    start_time = time.time()

    # 3. BOUCLE DE FILTRAGE
    try:
        for sample in tqdm.tqdm(dataset, unit=" tracks"):
            
            # Récupération brute
            raw_genre = sample.get('genres_scraped')
            
            if raw_genre:
                # Normalisation en liste pour traitement uniforme
                current_genres_list = []
                
                if isinstance(raw_genre, str):
                    current_genres_list.append(raw_genre)
                elif isinstance(raw_genre, list):
                    current_genres_list = raw_genre
                
                # Vérification
                match_found = False
                for g in current_genres_list:
                    if isinstance(g, str):
                        clean_g = g.strip().lower()
                        # On vérifie si c'est exactement "jazz"
                        if clean_g in TARGET_GENRES:
                            match_found = True
                            break 
                
                if match_found:
                    jazz_count += 1
                    
                    # On sauvegarde les 5 premiers
                    if len(examples) < 5:
                        examples.append(sample)

    except KeyboardInterrupt:
        print("\nScan interrompu par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur critique : {e}")

    # 4. RÉSULTATS
    duration = time.time() - start_time
    print("\n" + "="*50)
    print("RÉSULTATS FINAUX")
    print("="*50)
    print(f"Temps écoulé : {duration/60:.2f} minutes")
    print(f"TOTAL MUSIQUES (Jazz Uniquement) : {jazz_count}")
    print("="*50)

    print("\n--- DÉTAIL DES 5 PREMIERS EXEMPLES ---")
    for i, ex in enumerate(examples, 1):
        print(f"\nExample {i} (Genre trouvé: {ex.get('genres_scraped')}):")
        print("-" * 30)
        for key, value in ex.items():
            val_str = str(value)
            if len(val_str) > 150: 
                val_str = val_str[:150] + "..."
            print(f" • {key}: {val_str}")

if __name__ == "__main__":
    main()