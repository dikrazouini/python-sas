def prix_course(prix,heure):
    if(heure>23 or heure<0 or prix<0):
          apayer="erreur"  
    elif(heure>=20 or heure<6):
          apayer=prix*1.5
    elif(heure<20 or heure>=6):
          apayer=prix
    return apayer
print (prix_course(10,20))
assert prix_course(0,0)==0
assert prix_course(10,19)==10    
assert prix_course(10,20)==15
assert prix_course(10,5)==15
print("tout va bien")           