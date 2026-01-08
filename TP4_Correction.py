#!/usr/bin/env python
# coding: utf-8

## ### TP VISUALISATION ###

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import cm
from mpl_toolkits import mplot3d

## 1) Lire le fichier seloger.csv

seloger = pd.read_csv('seloger.csv',sep=';')
print(seloger)


## 2) Faire le camembert de la proportion d'annonces par zone

zone = seloger['MS Zoning'].unique()
nb_annonce = [list(seloger['MS Zoning']).count(z) for z in zone]

fig = plt.figure(figsize=(8,8)) #taille de la figure

explode = (0,0,0,0,0,0.08,0.16)
plt.pie(nb_annonce, explode=explode, labels=zone, startangle=90, labeldistance=1.05) 

plt.show()

## 3) Visualiser le nuage de point du prix par rapport à la superficie

prix = [i/1000 for i in seloger["SalePrice"]]
superficie = seloger["LivingArea"]

fig = plt.figure(figsize=(10,8))

plt.scatter(superficie,prix,marker='+',alpha=0.5)
plt.xlabel('superficie ()')
plt.ylabel('prix (k€)')

## 4) Matrice de corrélation entre les différentes caractéristiques du dataframe

fig = plt.figure(figsize=(12,10))

g = sns.heatmap(seloger.corr(numeric_only=True),cmap=cm.bwr)

## 5) Histogramme du loyer moyen par zone

zone = list(set(seloger['MS Zoning']))

data = {}

for z in zone :
    data.update({z:round(np.mean(seloger['SalePrice'][seloger['MS Zoning']==z])/1000,0)})

fig = plt.figure(figsize=(12,8))

plt.bar(data.keys(),data.values())

plt.ylabel('prix_moyen (k€)')
plt.xlabel('zone')

plt.show()

## 6) Prix du logement en fonction de sa superficie et de sa qualité (3D Graph)

prix = [i/1000 for i in seloger["SalePrice"]]
superficie = seloger["LivingArea"]
qualite = seloger["Overall Qual"]

fig=plt.figure(figsize=(15,10))

ax = plt.axes(projection='3d')
p = ax.scatter3D(qualite, superficie, prix, c=seloger["Overall Qual"], cmap=cm.plasma_r, alpha=0.5, s=15, marker='+')

ax.set_xlabel('qualite',rotation=340,fontsize=12)
ax.set_ylabel('superficie ()',fontsize=12)
ax.set_zlabel('prix (k€)', rotation=90,fontsize=12)

fig.colorbar(p,shrink=0.7, aspect=30)

plt.show()

