def prix(age, etudiant):
    if etudiant:
        return 16
    if age < 12:
        return 10
    return 20

print(prix(10, True))  # 16 : erreur métier
