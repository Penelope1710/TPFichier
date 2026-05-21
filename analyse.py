with open('data/pingouins.txt', 'r') as f:
    lines = f.readlines()

annee_actuelle = 2024

with open('resultat.txt', 'w') as f:

    # 1. Nombre total de pingouins
    f.write(f"Nombre total de pingouins : {len(lines)}\n")

    # 2 & 3. Espèces
    especes = []
    pingouins = {}
    for line in lines:
        id, espece, ile, longueur_bec, profondeur_bec, longueur_nageoir, poids, sex, annee_naissance = line.split(',')
        pingouins[id] = int(longueur_bec)
        print(espece)
        if espece not in especes:
            especes.append(espece)
    f.write(f"\nNombre d'espèces : {len(especes)}\n")

    for espece in especes:
        count = 0
        for line in lines:
            colonne = line.split(',')
            if colonne[1] == espece:
                count += 1
        f.write(f"  {espece} : {count}\n")

    # 4 & 5. Îles
    iles = []
    for line in lines:
        colonne = line.split(',')
        ile = colonne[2]
        if ile not in iles:
            iles.append(ile)
    f.write(f"\nNombre d'îles : {len(iles)}\n")
    for ile in iles:
        count = 0
        for line in lines:
            colonne = line.split(',')
            if colonne[2] == ile:
                count += 1
        f.write(f"  {ile} : {count}\n")

    # 6. Longueur moyenne des becs
    total = 0
    count = 0
    for line in lines:
        colonne = line.split(',')
        long_bec = colonne[3]
        if long_bec != 'NA':
            total += float(long_bec)
            count += 1
    f.write(f"\nLongueur moyenne des becs : {total/count:.2f} mm\n")

    # 7. Plus grande profondeur de bec
    max_prof = 0
    for line in lines:
        colonne = line.split(',')
        prof_bec = colonne[4]
        if prof_bec != 'NA':
            if float(prof_bec) > max_prof:
                max_prof = float(prof_bec)
    f.write(f"\nPlus grande profondeur de bec : {max_prof:.2f} mm\n")

    # 8. Pingouins par sexe
    sexes = []
    for line in lines:
        colonne = line.split(',')
        sexe = colonne[7]
        if sexe not in sexes:
            sexes.append(sexe)
    for sexe in sexes:
        count = 0
        for line in lines:
            colonne = line.split(',')
            if colonne[7] == sexe:
                count += 1
        f.write(f"\n{sexe} : {count}\n")

    # 9 & 10. Âges
    max_naissance = 0
    min_naissance = annee_actuelle
    for line in lines:
        colonne = line.split(',')
        naissance = colonne[8].strip()
        if naissance != 'NA':
            annee = int(naissance)
            if annee > max_naissance:
                max_naissance = annee
            if annee < min_naissance:
                min_naissance = annee
    f.write(f"\nÂge du plus jeune : {annee_actuelle - max_naissance} ans\n")
    f.write(f"Âge du plus âgé : {annee_actuelle - min_naissance} ans\n")

print("Résultats écrits dans resultat.txt")