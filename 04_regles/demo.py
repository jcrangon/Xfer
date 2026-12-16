def autorise(badge):
    return badge in {'A12', 'B34'}
for badge in ['A12', 'X99']:
    print(badge, autorise(badge))
