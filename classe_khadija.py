#classe de khadija: Data(), Fishing(), savingSystem(), csv files + folder for assetz, stats()
import pandas as pd
import random
import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image  # c'est une librairie qui manipule les images png, jpg, etc
from classes_Émilie import Timer



class Data():
    def __init__(self, file):
        self.file = str(file) #file lien/nom
        self.dataFrame = self.readFile() # c'est le dataframe soit le tableau en version pandas

        if self.dataFrame is not None:
            self.fishEncyclopedia = self.initFishDict() # executer direct après init + c'est un dictionnaire
            self.fishEncyclopediaTanganyika = self.initEnviroFishDict("Tanganyika") #que de l'environnement Tanganyika
            self.fishEncyclopediaAmazone = self.initEnviroFishDict("Amazone") #que de l'environnement Amazone
            self.fishEncyclopediaTaïwan = self.initEnviroFishDict("Taïwan") #que de l'environnement Taïwan
            self.trash = self.initTrashList() #c'est un dictionnaire
            
        
    def readFile(self): #transporter le csv à un dataFrame
        try:
            df = pd.read_csv(self.file, delimiter = ';')
            df = pd.DataFrame(df) #conversion au dataframe/ tableau plus beau

        except Exception as e:
            print(e)
            return None
                    
        return df

    
    def initFishDict(self): # initialiser la liste du poisson item
        fishDict = {}
        for i in range(len(self.dataFrame)):
            if self.dataFrame.at[i,"isFish"] == True: #seulement les poissons
                name = self.dataFrame.iloc[i, 0]
                value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                fishDict[name] = value # exemple: poisson rouge : weight: 23 size: 4 etcetc il n'y a pas le nom du poisson dans le dict
                '''
                exemple: poissondict:
                clownfish: 
                {'weight': 23, 'size': 4, 'rarity': 2, 'isFish': True} <- dictionnaire 
                '''
        return fishDict


    def initEnviroFishDict(self, enviro):
        enviroFishDict = {}
        for i in range(len(self.dataFrame)):
            if self.dataFrame.at[i,"environment"] == enviro: #seulement les poissons de l'environnement choisi
                name = self.dataFrame.iloc[i, 0]
                value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                enviroFishDict[name] = value # exemple: poisson rouge : weight: 23 size: 4 etcetc il n'y a pas le nom du poisson dans le dict
        return enviroFishDict
    

    def initTrashList(self):
        trashDict = {}
        for i in range(len(self.dataFrame)):
            if self.dataFrame.at[i,"isFish"] == False: #seulement les dechets
                name = self.dataFrame.iloc[i, 0]
                value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                trashDict[name] = value 
        return trashDict



    #getters
    def getFishEncyclopedia(self):
        return self.fishEncyclopedia # retourne un dictionnaire le gros truc
    
    def getTrash(self):
        return self.trash # retourne un dictionnaire le gros truc
    
    def getFishNameList(self):
        fishNames = [name for name in self.fishEncyclopedia.keys()]
        return fishNames #retourne la liste de tous les noms des poisssons

    def getEnviroFishNameList(self, enviro):
        if enviro == "Tanganyika":
            fishNames = [name for name in self.fishEncyclopediaTanganyika.keys()]
            return fishNames #retourne la liste de tous les noms des poisssons
        elif enviro == "Amazone":
            fishNames = [name for name in self.fishEncyclopediaAmazone.keys()]
            return fishNames
        elif enviro == "Taïwan":
            fishNames = [name for name in self.fishEncyclopediaTaïwan.keys()]
            return fishNames
        
    
    def getTrashNameList(self):
        trashNames = [name for name in self.trash.keys()]
        return trashNames #retourne la liste de tous les noms des déchets
    
    def getAllNamesList(self):
        all = []
        all.extend(self.getTrashNameList())
        all.extend(self.getFishNameList())
        return all # retourne tous les noms des objets

    def getEnviroAllNamesList(self, enviro):
        all = []
        all.extend(self.getTrashNameList())
        all.extend(self.getEnviroFishNameList(enviro))
        return all # retourne tous les noms des objets de l'enviornnement

    
    def getFishAllStatsList(self): #tres specifique:elle prend les stats du dict et les met dans une list exemple de l'affichage list(1,23,hello,1212)
        fishStats = [value for dictio in self.fishEncyclopedia.values() for value in dictio.values()] # rentre dans le premier dict, et puis dans le deuxiemeet extrait les stats du dict 2
        return fishStats # retourne TOUS les valeurs et les mets dans une liste
    
    def getFishSpecificStatsList(self, name): #tres specifique: au lieu de retourner les valeurs du poisson dans un dict, elle le fait liste style
       valueDict = self.fishEncyclopedia[name] #retourne le dictionnaire des stats du poisson
       fishNameStats = [value for value in valueDict.values()]
       return fishNameStats
    
    def getFishSpecific(self, name):
        return self.fishEncyclopedia[name] # retourne les stats du poissons (dans un dictionnaire)
    
    def getTrashSpecific(self,name):
        return self.trash[name] #retourne les stats du dechets dans un dictionnaire
        
class SavingSystem():
    def __init__(self, user, file, data):
        
     # à revoir faut mettre tous les attributs to save! (for loading/ pour chaque partie)
        #on save ca pour la premiere fois
        self.inventoryTotal = user.getUserInventoryTotal()
        self.username = user.getUserName()
        self.level = user.getUserLevel()
        self.playedBefore = False
        self.file = file
        self.user = user
        self.data = data
        self.selectedEnviro = user.getUserSelectedEnviro()

        #pour les stats
        self.nbFish = 0
        self.nbTrash = 0
        self.nbPercentageCompletion = 0
        self.fileStats = file
        
        
        #on a besoin de getters et setters:
        # getters so we can be able to read the info after
    def getInv(self):
        return self.inventoryTotal
    
    def getUsername(self):
        return self.username
    
    def getLevel(self):
        return self.level
    
    def getPlayedBefore(self):
        return self.playedBefore

    def getSelectedEnviro(self):
        return self.selectedEnviro
    
        # setters so we can be able to save stuff
    def setInv(self, newInventory):
        self.inventoryTotal = newInventory
        self.user.setUserInventoryTotal(self.inventoryTotal)

    def setUsername(self, newUsername):
        self.username = newUsername
        self.user.setUserName(self.username)

    def setLevel(self, newLevel):
        self.level = newLevel
        self.user.setUserLevel(self.level)

    def setPlayedBefore(self, status):
        self.playedBefore = status

    def setNbFish(self, nbFish):
        self.nbFish = nbFish

    def setNbTrash(self, nbTrash):
        self.nbTrash = nbTrash

    def setNbPercentageCompletion(self, percentageCompletion):
        self.nbPercentageCompletion = percentageCompletion

    def setSelectedEnviro(self, enviro):
        self.selectedEnviro = enviro


    def loadingFromCsv(self, file):
            from classes_Émilie import Catch
            try:
                df = pd.read_csv(file)
            except Exception as e:
                print(e)
                return

            #nom et niveau
            if len(df) > 0:
                self.username = str(df.loc[0,"Username"])
                self.selectedEnviro = str(df.loc[0,"SelectedEnviro"])
                self.level = int(df.loc[0,"Level"])
                self.playedBefore = df.loc[0,"Status"]
                self.user.setUserName(self.username)
                self.user.setUserSelectedEnviro(self.selectedEnviro)
                self.user.setUserLevel(self.level)

            tempInvTotal = []
            tempInvTanganyika = []
            tempInvAmazone = []
            tempInvTaïwan = []
            for i in range(len(df)):
                # si c'était une partie avec 0 catch
                if df.loc[i, "Name"] == "None":
                    continue

                catchTemp = Catch(self.data, self.selectedEnviro)
                catchTemp.setName(df.loc[i,"Name"])
                catchTemp.setWeight(float(df.loc[i,"Weight"]))
                catchTemp.setSize(float(df.loc[i,"Size"]))
                catchTemp.setIsFish(bool(df.loc[i,"IsFish"]))
                catchTemp.setDescription(df.loc[i,"Description"])
                catchTemp.setRarity(df.loc[i,"Rarity"])
                catchTemp.setEnvironment(df.loc[i,"Environment"])
                if catchTemp.getEnvironment() == "Tanganyika":
                    tempInvTanganyika.append(catchTemp)
                if catchTemp.getEnvironment() == "Amazone":
                    tempInvAmazone.append(catchTemp)
                if catchTemp.getEnvironment() == "Taïwan":
                    tempInvTaïwan.append(catchTemp)
                catchTemp.setTimeFishing(df.loc[i,"TimeFishing"])
                tempInvTotal.append(catchTemp)

            self.inventoryTotal = tempInvTotal      
            self.user.setUserInventoryTotal(self.inventoryTotal)
            self.user.setUserInventoryTanganyika(tempInvTanganyika)
            self.user.setUserInventoryAmazone(tempInvAmazone)
            self.user.setUserInventoryTaïwan(tempInvTaïwan)
            
            # met à jour les compteurs de poissons et déchets
            nb_fishTotal = sum(1 for item in tempInvTotal if item.isFish)
            self.user.setUserNbFishTotal(nb_fishTotal)
            self.user.setUserNbTrashTotal(len(tempInvTotal) - nb_fishTotal)
            self.user.setUserNbCatchTotal(len(tempInvTotal))

            nb_fishTanganyika = sum(1 for item in tempInvTanganyika if item.isFish)
            self.user.setUserNbFishTanganyika(nb_fishTanganyika)
            self.user.setUserNbTrashTanganyika(len(tempInvTanganyika) - nb_fishTanganyika)
            #if hasattr(self.user, 'setUserNbCatchTanganyika'):
            self.user.setUserNbCatchTanganyika(len(tempInvTanganyika))

            nb_fishAmazone = sum(1 for item in tempInvAmazone if item.isFish)
            self.user.setUserNbFishAmazone(nb_fishAmazone)
            self.user.setUserNbTrashAmazone(len(tempInvAmazone) - nb_fishAmazone)
            self.user.setUserNbCatchAmazone(len(tempInvAmazone))

            nb_fishTaïwan = sum(1 for item in tempInvTaïwan if item.isFish)
            self.user.setUserNbFishTaïwan(nb_fishTaïwan)
            self.user.setUserNbTrashTaïwan(len(tempInvTaïwan) - nb_fishTaïwan)
            self.user.setUserNbCatchTaïwan(len(tempInvTaïwan))

            return 'chargement du fichier'

    def savingToFile(self):
    # si l'inventaire est vide, ligne placeholder pour garder le nom et le niveau
        if len(self.getInv()) == 0:
            data = {
                "Name" : ["None"],
                "Weight" : [0.0],
                "Size" : [0.0],
                "IsFish" : [False],
                "Description" : ["None"],
                "Rarity" : ["None"],
                "Environment" : ["None"],
                "TimeFishing" : [0],
                "Username" : [self.getUsername()],
                "Level" : [self.getLevel()],
                "Status" : [self.getPlayedBefore()],
                "SelectedEnviro" : [self.getSelectedEnviro()]
            }
        else:
            data = {
                "Name" : [i.getName() for i in self.getInv()],
                "Weight" : [i.getWeight() for i in self.getInv()],
                "Size" : [i.getSize() for i in self.getInv()],
                "IsFish" : [i.getIsFish() for i in self.getInv()],
                "Description" : [i.getDescription() for i in self.getInv()],
                "Rarity" : [i.getRarity() for i in self.getInv()],
                "Environment" : [i.getEnvironment() for i in self.getInv()],
                "TimeFishing" : [i.getTimeFishing() for i in self.getInv()],
                "Username" : [self.getUsername()] * len(self.getInv()),
                "Level" : [self.getLevel()] * len(self.getInv()),
                "Status" : [self.getPlayedBefore()] * len(self.getInv()),
                "SelectedEnviro" : [self.getSelectedEnviro()] * len(self.getInv())
            }

        df = pd.DataFrame(data)
        df.to_csv(self.file, index = False)
        return 'sauvegardement du fichier'

    def savingStats(self, enviro):

        environnement = ""

        if enviro == "Tous":
            environnement = "Total des environnements"
                
        elif enviro == "Tanganyika":
            environnement = "Lac Tanganyika"
        
        elif enviro == "Amazone":
            environnement = "Amazone"
        
        elif enviro == "Taïwan":
            environnement = "Taïwan"
        
        data = {
            "Environnement" : [environnement],
            "Nombre de poissons attrapés" : [self.nbFish],
            "Nombre de déchets attrapés" : [self.nbTrash],
            "Pourcentage de poissons découverts" : [self.nbPercentageCompletion]
        }
    
        df = pd.DataFrame(data)
        df.to_csv(self.fileStats, index = False)
        return 'sauvegardement des statistiques'

                
class StatsPlot(ctk.CTkFrame):
    
    def __init__(self,master,user,x,y):
        super().__init__(master)
        self.fishCollected, self.trashCollected = self.filtrate(user)
        self.all = len(user.getUserInventory())
        self.canvas = self.ploting(x,y)

    def filtrate(self,user):
        inventory = user.getUserInventory()
        trash = 0 
        fish = 0
        for item in inventory:
            if item.getIsFish(): #redo the getters
                fish += 1
            else:
                trash += 1 
        return fish, trash

    def ploting(self,x,y):
        fishPercentage = (self.fishCollected / self.all) * 100
        trashPercentage = (self.trashCollected / self.all) * 100
        values = [fishPercentage,trashPercentage]
        names = ["Nombre de poissons déja péché", "Nombre d'ordures déja péché"]

        figure = Figure(figsize = (x,y), dpi = 100) #dpi cest la resolution et figsize cest la taille, figure is the blank space where the graph will be drawn
        subplot = figure.add_subplot(111) #notre graph, add tells it to add space in the canvas for the plot, 111 its to say take the whole space
    
        subplot.pie(values, labels=names, autopct = "%1.0f%%")
        subplot.set_title("Progrès de l'utilisateur")
        canvas = FigureCanvasTkAgg(figure, master = self)
        canvas.draw() #connects the empty space with the graph
        return canvas
        
    def getGraph(self):
        return self.canvas
    def placeGraph(self,x,y):
        self.canvas.get_tk_widget().pack(padx= x, pady= y)
        
    '''
    cette classe va stocker les stats et en tirer de lobjet user. ainsi, elle gère la création du graphique
    nb of fish collected
    graph: circle to compare nb of fish and trash collected
    
    '''
class Fishing(ctk.CTkFrame):
    def __init__(self,master,catch):
        super().__init__(master)
        '''
        one def for the attendez, one for the click one for the finish
        '''
        
        self.catch = catch # needs to be randomised before so you do fish(random choice of fish)
        self.clicks = None
        self.timerPassed= Timer(self.master,self.catch.getTimeFishing())
        self.timerPassed.updatetimerWithoutPrint()
        self.timer = None
        self.win = False
        self.fishingActive = False
        #updates the clicks and timer and prepares for stage 2 
        self.waiting()
        #stage 2 and forth will have to be manually done

    def waiting(self):
         # it defines the clicks and timer if the first timer finished
        if self.timerPassed.getIsFinished():
            self.clicks = self.catch.getNbClicks()
            self.timer = Timer(self.master,self.catch.getTimeWaiting())
            self.fishingActive = True
        else: # if the first timer didnt finish it wait a bit and redo the waiting function
            self.master.after(20,self.waiting)

    def reducingClicks(self):
        if self.fishingActive and self.clicks is not None:
            self.clicks = self.clicks - 1
        
    def checkFinalStatus(self):
        if self.timer.getIsFinished() == False and self.clicks == 0 and self.fishingActive:
            return True
        if self.timer.getIsFinished() == True and self.clicks != 0 and self.fishingActive:
            return False

    #getters
    def getNbClicks(self):
        return self.clicks
    
    def getTimer(self):
        return self.timer
    
    def getWinStatus(self):
        return self.win
    
    def getCatch(self):
        return self.catch
    
    def getTimePassedFirstStage(self):
        return self.timerPassed

#setter
    def setWinStatus(self, status):
        self.win = status
        
class ImageConfig():
    def __init__(self, fileLight, fileDark, x, y):
        
        temp = self.readFile(fileLight, fileDark)
        if temp is not None:
            self.fileLight, self.fileDark = temp
            self.x = x
            self.y = y
            self.myImg = self.createImage()

    def readFile(self, file1, file2): 
        try:
           Image.open(file1)
           Image.open(file2)
        except Exception as e:
            print(e)
            return None
                        
        return file1,file2
    
    def createImage(self):
        img = ctk.CTkImage(light_image=Image.open(self.fileLight), dark_image=Image.open(self.fileDark), size=(int(self.x), int(self.y)))
        return img
    
    def getImage(self):
        return self.myImg

class GifImage(ctk.CTkFrame): #OPTIONELLE A REVOIR ET TESTER SI CA FONCTIONNE
    def __init__(self,master, file, x, y, width, height, wait):
        super().__init__(master)
        if self.checkFile(file) != None:
            self.file = file # cest comme si jai fait au fond self.file= file
            self.x = x
            self.y = y 
            self.width = width
            self.height = height
            self.wait = wait
            self.showAnimation()
        

    def checkFile(self,file): #avant meme de commencer on check si l'image n'a pas de probleme
        try:
            Image.open(file)
        except Exception as e:
            print(e)
            return None
        return file
    
    def showAnimation(self):
        openImg = Image.open(self.file)
        self.showAnim = None
        frames = openImg.n_frames #n_frames indique le nb d'image qui se trouve dans ce gif
        img = []

        for i in range(frames):
            openImg.seek(i)
            img.append(ctk.CTkImage(light_image= openImg.copy(), size=(self.width, self.height)))
        gifLabel = ctk.CTkLabel(self.master, text = "",width = self.width, height = self.height) # on revient avec ctk pour que ca soit compatible
        gifLabel.place(x = self.x, y = self.y) # ou le placer
                 
        def animation(count):
            newImg = img[count] # on commence avec ce frame precis
            gifLabel.configure(image = newImg) # on prend le label et on le transforme en img
            count += 1 # prochaine img

            if count == frames: # si on arrive a la fin
                count = 0 # on reset le compte pour qu'on puisse loop apres
            self.showAnim = self.master.after(self.wait, lambda: animation(count) ) # on attend self.wait de seconde avant de refaire la fonction: de plus lambda fais que la fct ne s'eexecute pas immediatement, et d'attendre jusqu'a ce que la condition soit satisfaite
        animation(0) # on fait demarer lanimation le zero cest le debut soit le count 0

