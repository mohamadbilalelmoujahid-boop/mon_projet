from abc import ABC, abstractmethod

class ObjetPostal(ABC):
    def __init__(self, nom, adresse, code_postal, ville, recommande=False):
        self.nom = nom 
        self.adresse = adresse 
        self.code_postal = code_postal
        self.ville = ville 
        self.recommande = recommande

    @abstractmethod
    def calcule_prix(self):
        pass

    def __str__(self):
        return f"Nom: {self.nom}, Adresse: {self.adresse}, Code Postal: {self.code_postal}, Ville: {self.ville}, Recommandé: {self.recommande}"


class Letter(ObjetPostal):
    def __init__(self, nom, adresse, code_postal, ville, poids, recommande=False): 
        super().__init__(nom, adresse, code_postal, ville, recommande)
        self.poids = poids

    def calcule_prix(self):
        prix = 5.0
        if self.recommande:
            prix += 15.0
        if self.poids > 20:
            surplus = self.poids - 20
            tranches = surplus // 10
            prix += tranches * 2
        return prix    


class Colis(ObjetPostal):
    def __init__(self, nom, adresse, code_postal, ville, poids, volume, recommande=False):
        super().__init__(nom, adresse, code_postal, ville, recommande)
        self.poids = poids
        self.volume = volume

    def calcule_prix(self):
        prix = (self.volume * 3.5) + (self.poids * 2)
        if self.recommande:
            prix *= 1.2  # +20%
        return prix
