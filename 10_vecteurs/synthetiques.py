import math
question = (0.9, 0.1)
docs = {'velo': (1,0), 'train': (0.8,0.2), 'recette': (0,1)}
def cos(a,b):
    return sum(x*y for x,y in zip(a,b))/(math.hypot(*a)*math.hypot(*b))
for nom, v in sorted(docs.items(), key=lambda p: cos(question,p[1]), reverse=True):
    print(nom, round(cos(question,v), 3))
