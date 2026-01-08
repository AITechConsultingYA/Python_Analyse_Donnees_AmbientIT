#!/usr/bin/env python
# coding: utf-8

# In[19]:

#Prend une ligne et retourne un dictionnaire
def parser_log_line(ligne):
    #146.204.224.152 - feest6811 [21/Jun/2019:15:45:24 -0700] "POST /incentivize HTTP/1.1" 302 4622
    #159.253.153.40 - - [21/Jun/2019:15:46:10 -0700] "POST /e-business HTTP/1.0" 504 19845
    # diviser la ligne : ligne.split()
    """
    contenu = ligne.split()
    # créer un dictionnaire
    return {
        "IP" : contenu[0],
        "User" : "***" if contenu[2]=="-" else contenu[2],
        "Date" : contenu[3][1:12],
        "Time" : contenu[3][13:21],
        "request" : contenu[5]+" "+contenu[6]+" "+contenu[7]
    }
    """
    try : 
        contenu = re.findall("(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - ([\w-]+) \[(\d{1,2}\/\w{3}\/\d{4}):(\d{2}:\d{2}:\d{2}) -\d{4}\] \"([\w\W]+)\"[\d\s\n]*", ligne)
        contenu = list(contenu[0])
        return {
            "IP" : contenu[0],
            "User" : "***" if contenu[1]=="-" else contenu[1],
            "Date" : contenu[2],
            "Time" : contenu[3],
            "request" : contenu[4]
        }
    except Exception:
        print("Format de log incompatible !")
    
#Prend un chemin de fichier et retourner une liste de dictionnaire 
def parser_log_fichier(chemin):
    try:
        # ouvrir le fichier en lecture
        with open(chemin, "r") as log_file:
            #appeler pour chaque ligne la fonction parser_log_ligne()
            #ajouter le dictionnaire à la liste des dictionnaires
            #retourner la liste
            return [parser_log_line(ligne) for ligne in log_file]
    except Exception:
        print("Fichier source non trouvé !")
    
    
def generer_csv(liste_dictionnaires, chemin):
    try:
        #ouvrir le fichier en ecriture
        with open(chemin, "w") as fichier_csv :
            #insérer une ligne de titres :  IP,User,Date,Time,Request
            fichier_csv.write("IP,User,Date,Time,Request\n")
            #pour chaque ligne dans la liste écrire le contenu dans le fichier séparé par des ","
            for e in liste_dictionnaires:
                fichier_csv.write(e['IP']+","+e['User']+","+e['Date']+","+e['Time']+","+e['request']+"\n")
    except Exception : 
        print("Impossible d'écrire le csv dans : "+chemin)
        
#Fonction qui génére à partir d'un fichier log textuel un fichier log au format csv    
def main(chemin_source, chemin_destination):
    # récupérer une liste de dictionnaires : parser_log_fichier()
    liste_dictionnaires = parser_log_fichier(chemin_source)
    # generer le fichier csv à parti de la liste : generer_csv
    generer_csv(liste_dictionnaires, chemin_destination)
    
if __name__ == "__main__":
    main("logdata.txt","logdata.csv")






