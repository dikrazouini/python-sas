def factorielle(n):
    result=1
    for i in range(1,n+1):
        result=result*i
    return result
print(factorielle(0))
def est_carre_parfait(nombre):
    if nombre <0:
        return False
    i=0
    while i*i <= nombre:
        if i*i==nombre:
            return True
        i=i+1
    return False
print(factorielle(0))
print(factorielle(5))
print(est_carre_parfait(49))
print(est_carre_parfait(50))