#!/usr/bin/env python
# coding: utf-8

import pandas as pd

data1 = pd.DataFrame({'col1':[1,2,3,4], "col2":[10,20,30,40]}, 
                     index=["a","b","c","d"])
print(data1)

data2 = pd.DataFrame({'colX':[1,2,3], "colY":[10,20,30]}, index=["A","B","C"])
print(data2)

# Afficher l'index
print("Index data1 : ", data1.index)

index2 = data1.index.append(data2.index)
print("Concaténation d'index : ", index2)

data3 = pd.DataFrame({'col1':[1,2,3,4,5,6,7], "col2":[10,20,30,40,50,60,70]},
                    index = index2)
print(data3)
#isin : vérifier si les labels de l'index appartiennent à un ensemble bien défini

print("index2",index2)

print("Les labels sont dans [a,b,c,d,e,f]", index2.isin(['a','b','c','d','e','f']))

index2 = index2.delete([0,1])
print(index2)

index2 = index2.insert(0,'A')
print(index2)
print(index2.difference(data1.index))
print(data1.index.difference(index2))
print(index2.is_unique)
print(data1.index.is_unique)
print(index2.unique())


