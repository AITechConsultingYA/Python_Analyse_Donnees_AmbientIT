#!/usr/bin/env python
# coding: utf-8

import pandas as pd

#lire le fichier et générer un dataframe
df = pd.read_csv("housing.csv")

print(df.shape)

#supprimer les colonnes dont la moitié des valeurs est manquante
df.dropna(axis=1, thresh=df.shape[0]//2, inplace=True)

print(df.shape)

#supprimer les lignes ducpliquées
df.drop_duplicates(inplace=True)

print(df.shape)

#sauvegarder le résultat dans un fichier
df.to_csv("d:/PythonDataAnalysis/cleaned_housing.csv")
