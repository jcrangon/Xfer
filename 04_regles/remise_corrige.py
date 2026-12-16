def prix(age, etudiant):
    if age < 12:
        return 10
    if etudiant:
        return 16
    return 20

assert prix(10, True) == 10
print(prix(10, True))
