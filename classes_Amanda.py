# Classes de Amanda
'''
Le fonctionnement des écrans est plutôt simple:
Il y a une classe qui s'occupe de l'écran principale et fait les changements de frame
Chaque frame est une classe, ce qui simplifie la programmation et la rend claire.

'''

import customtkinter as ctk
from classes_Émilie import User, Catch, Timer
from classe_khadija import ImageConfig, Data, SavingSystem, GifImage
from PIL import Image, ImageEnhance
import sys

##Pour les stats
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg



class TitleScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        #image pour le background
        bg = ImageConfig(r"assets/mainMenu.jpeg",r"assets/mainMenu.jpeg", self.master.window_width,self.master.window_height)

        self.bg_label = ctk.CTkLabel(self, text = '', image = bg.getImage())
        self.bg_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)

        self.menu_card = ctk.CTkFrame(
            self, 
            fg_color="#f1e9c8",
            width=400
        )
        self.menu_card.place(relx=0.5, rely=0.5, anchor="center")

        # Titre
        self.title_label = ctk.CTkLabel(
            self.menu_card, 
            text="Fish le poisson", 
            font=("arial", 24, "bold"),
            text_color="#1f3323"
        )
        self.title_label.pack(pady=(25, 5), padx=25)

        subtitle = ctk.CTkLabel(
            self.menu_card, 
            text="Pêchez les tous!", 
            font=("arial", 16, "italic"),
            text_color="#52796f"
        )
        subtitle.pack(pady=(0, 20))

        # boutons
        btn_w = 200
        btn_h = 38
        btn_font = ("arial", 13, "bold")
        btn_rad = 10

        if self.master.user.getUserName() is not None:
            self.play_btn = ctk.CTkButton(self.menu_card, text='Continuer', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#3d5a45", hover_color="#2c4232", command=self.on_play)
            self.play_btn.pack(pady=5)

            self.new_play_btn = ctk.CTkButton(self.menu_card, text='Nouvelle Partie', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#b12626", hover_color="#851c1c", command=self.on_new_play)
            self.new_play_btn.pack(pady=5)
        else:
            self.play_btn = ctk.CTkButton(self.menu_card, text='Nouvelle Partie', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#3d5a45", hover_color="#2c4232", command=self.on_new_play)
            self.play_btn.pack(pady=5)

        self.load_btn = ctk.CTkButton(self.menu_card, text='Charger', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#52796f", hover_color="#3d5a45", command=self.on_load)
        self.load_btn.pack(pady=5)

        self.credit_btn = ctk.CTkButton(self.menu_card, text='Crédits', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#52796f", hover_color="#3d5a45", command=self.credit_frame)
        self.credit_btn.pack(pady=5)

        self.quit_btn = ctk.CTkButton(self.menu_card, text='Quitter', font=btn_font, width=btn_w, height=btn_h, corner_radius=btn_rad, fg_color="#8b3a3a", hover_color="#632525", command=self.master.on_closing)    
        self.quit_btn.pack(pady=(5, 25))

    def on_play(self):
        self.master.show_frame(GameScreen)
    def on_new_play(self):
        self.master.show_frame(newGameScreen)

    def on_load(self):
        path = ctk.filedialog.askopenfilename(initialdir="saves",filetypes=[("Fichiers CSV", "*.csv")])
        if path:
            saving = SavingSystem(self.master.user, path, self.master.data)
            saving.loadingFromCsv(path)
            self.master.show_frame(GameScreen)

    def credit_frame(self):
        self.master.show_frame(CreditScreen)

    

class newGameScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.configure(fg_color="#9fb498") 

        self.card = ctk.CTkFrame(self, fg_color="#dee6ed", corner_radius=15, width=500)
        self.card.place(relx=0.5, rely=0.5, anchor="center")

        # Titre
        title = ctk.CTkLabel(self.card, text="Bienvenue dans Fish le poisson !", font=("arial", 20, "bold"), text_color="#1f2937")
        title.pack(pady=(25,10), padx=30)

        # explication du jeu
        intro_text = (
            "Lancez votre ligne et surveillez l'étang.\n"
            "Cliquez vite dès que ça mord pour remonter la prise. \n"
            "Complétez votre carnet avec les poissons les plus rares!"
        )
        self.desc_label = ctk.CTkLabel(self.card, text=intro_text, font=("arial", 13), justify="left")
        self.desc_label.pack(pady=10, padx=30)

        # Demande du nom
        self.label = ctk.CTkLabel(self.card, text="Entrez votre nom de pêcheur :", font=("arial", 13, "bold"), text_color="#1f2937")
        self.label.pack(pady=(15, 5))

        self.entry = ctk.CTkEntry(self.card, placeholder_text="Écrire ici...", width=260, height=35, corner_radius=8)
        self.entry.pack(pady=5)

        # Bouton Jouer
        self.button = ctk.CTkButton(
            self.card, 
            text="Commencer à pêcher!", 
            font=("arial", 14, "bold"),
            command=self.on_next, 
            fg_color="#3d5a45", 
            hover_color="#2c4232", 
            corner_radius=10,
            height=40,
            width=260
        )
        self.button.pack(pady=(15, 25))

    def on_next(self):
        name = self.entry.get().strip()
        if name == "":
            self.label.configure(text = 'Veuillez entrer un nom valide !', text_color="#b12626")
        else:
            self.master.user.setUserSelectedEnviro("Tanganyika")
            self.master.user.setUserName(name)
            self.master.show_frame(GameScreen)

class GameScreen(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        # Création du la barre d'en haut (menu)
        self.create_top_bar()

        # Le frame qui contient les trois colonnes
        self.main_container = ctk.CTkFrame(self, fg_color="#9fb498")
        self.main_container.pack(expand=True, fill="both", padx=10, pady=5)

        # configuration des colonnes
        self.main_container.grid_columnconfigure(0, weight=2) #gauche
        self.main_container.grid_columnconfigure(1, weight=3) #centre
        self.main_container.grid_columnconfigure(2, weight=2) #droite
        self.main_container.grid_rowconfigure(0, weight=1)

        # création des 3 sections
        self.create_left_panel()
        self.create_center_panel()
        self.create_right_panel()
        

    ############################
    # La barre d'en haut (menu)#
    ############################
    def create_top_bar(self):
       self.top_menu = ctk.CTkFrame(self, bg_color = 'transparent')
       self.top_menu.pack(side="top", fill="x", padx=10, pady=(10, 5))

       ####Boutons#####

        #Bouton sauvegarder
       self.save_btn = ctk.CTkButton(self.top_menu, text = 'Sauvegarder', command = self.on_save,fg_color="#52796f", hover_color="#3d5a45", corner_radius=8)
       self.save_btn.pack(padx = (0,10), side = 'left')

        #Bouton Charger
       self.load_btn = ctk.CTkButton(self.top_menu, text = 'Charger', command = self.on_load,fg_color="#52796f", hover_color="#3d5a45", corner_radius=8)
       self.load_btn.pack(padx = 10, side = 'left')

        #Bouton Stats
       self.stats_menu = ctk.CTkOptionMenu(self.top_menu, values = ['Pour tout', 'Pour Lac Tanganyika', 'Pour Amazone', 'Pour Taïwan', 'Retourner'], command = self.on_stats, fg_color="#5297A8", button_color="#3773a3", button_hover_color="#3773a3", corner_radius=8)
       self.stats_menu.pack(padx = 10, side = 'left')
       self.stats_menu.set('Statistiques du jeu')

        #Bouton Enrivonnements
       self.enviro_btn = ctk.CTkButton(self.top_menu, text = 'Environnements', command = self.on_enviro,fg_color="#5297A8", hover_color="#3773a3", corner_radius=8)
       self.enviro_btn.pack(padx = 10, side = 'left')

       #Bouton retour
       self.back_btn = ctk.CTkButton(self.top_menu, text = 'Retourner au menu principal', command = self.on_return, fg_color="#52796f", hover_color="#3d5a45", corner_radius=8)
       self.back_btn.pack(padx = (10,0), side = 'right' )


       
       
    #####################################
    #Colonne gauche, joueur + inventaire#
    #####################################
    def create_left_panel(self):
        #Creation du l'écran de gauche
        self.left_panel = ctk.CTkFrame(self.main_container,fg_color="#9fb498")
        self.left_panel.grid(row = 0, column = 0, sticky = 'nsew', pady = 10, padx = 10)

        #--------------------------------------------
        #création du frame avec les info du joueur (nom, niveau, nmb de poissons)
        self.user_info_frame = ctk.CTkFrame(self.left_panel,fg_color="#dee6ed", height = 50)
        self.user_info_frame.pack(side = 'top', pady = (0,10), fill = 'x')
        #montre le nom du joueur
        self.user_name_label = ctk.CTkLabel(self.user_info_frame, text = self.master.user.getUserName(),font=("arial", 21, 'bold'), wraplength=200)
        self.user_name_label.pack(pady = 10, side = 'left', padx = 20)
        #montre le niveau du joueur
        self.user_level_label = ctk.CTkLabel(self.user_info_frame, text = f'Niveau : {self.master.user.getUserLevel()}')
        self.user_level_label.pack(pady = 4,anchor = 'e', padx = 20)
        #montre le nmb de poissons total attrapes
        self.user_fish_label = ctk.CTkLabel(self.user_info_frame, text = f'Poissons total : {self.master.user.getUserNbFishTotal()}')
        self.user_fish_label.pack(pady = 1,anchor = 'e', padx = 20)
        #montre le nb de poissons attrapes en cet environnement
        self.user_fishEnviro_label = ctk.CTkLabel(self.user_info_frame, text = f'Poissons ici : {self.master.user.getUserNbFishEnviro(self.master.user.getUserSelectedEnviro())}')
        self.user_fishEnviro_label.pack(pady = 4,anchor = 'e', padx = 20)

        #--------------------------------------------
        ##création du frame avec la ''librairie'' de tous les poissons qui est scrollable
        self.gallery_frame_scroll = ctk.CTkScrollableFrame(self.left_panel, fg_color="#dee6ed")
        self.gallery_frame_scroll.pack(side = 'top', pady = 5, fill = 'both', expand = True)
        self.gallery_frame_scroll.grid_columnconfigure(0, weight = 1)
        self.gallery_frame_scroll.grid_columnconfigure(1, weight = 1)

        
        current_row = 0
        current_column = 0

        self.gallery_dict = dict()
        for i in self.master.data.getEnviroFishNameList(self.master.user.getUserSelectedEnviro()):
            path = f"assets/{i}.png"
            current_fish_image = ImageConfig(path, path, 100, 100)
            current_button = ctk.CTkButton(self.gallery_frame_scroll,
                                           image=current_fish_image.getImage(),
                                             command = lambda i=i: self.selected_fish(i),
                                             border_color ="#66ce7f", 
                                             border_width=0,
                                             text = '',
                                             fg_color="#dee6ed",
                                             height=100,width=100,
                                             hover_color="#fcf8f8",
                                             corner_radius=0)
            current_button.grid(pady = 5, padx = 5,
                                row = current_row, 
                                column = current_column)
            
            if not any(catch.name == i for catch in self.master.user.inventoryTotal) :
                original_img = Image.open(path)

                enhancer = ImageEnhance.Brightness(original_img)
                dark_img = enhancer.enhance(0.15)

                ctk_dark_img = ctk.CTkImage(light_image=dark_img, 
                                                dark_image=dark_img, 
                                                size=(100, 100))

                current_button.configure(image = ctk_dark_img)


            self.gallery_dict[i] = current_button

            if current_column == 0:
                current_column = 1
            else:
                current_column = 0
                current_row +=1

    





    ###############################################
    #Colonne milieu, etang, timer, lancer la ligne#
    ###############################################
    def create_center_panel(self):
        self.center_panel = ctk.CTkFrame(self.main_container, fg_color="#9fb498")
        self.center_panel.grid(row = 0, column = 1, sticky = 'nsew', pady = 5, padx = 5)

        ##header avec le nom de l'environnement
        self.header_frame = ctk.CTkFrame(self.center_panel, 
                                    fg_color= "#dee6ed",
                                    corner_radius=10)
        self.header_frame.pack(fill = 'both', pady = 10, padx = 15)

        enviroName = ""
        enviroPathImage = ""

        if self.master.user.getUserSelectedEnviro() == "Tanganyika": 
            enviroName = "Lac Tanganyika"
            enviroPathImage = r"assets/Lac Tanganyika.png"
        elif self.master.user.getUserSelectedEnviro() == "Amazone":
            enviroName = "Amazone"
            enviroPathImage = r"assets/Amazone.png"
        elif self.master.user.getUserSelectedEnviro() == "Taïwan":
            enviroName = "Taïwan"
            enviroPathImage = r"assets/Taïwan.png"

        self.environment_name_label = ctk.CTkLabel(self.header_frame, 
                                    text= enviroName, 
                                    font=('ariel', 15, 'bold'))
        self.environment_name_label.pack(padx = 10, pady = 5,side = 'left')


        environment_img = ImageConfig(enviroPathImage, enviroPathImage, 360, 360)
        self.environment_label = ctk.CTkLabel(self.center_panel, image=environment_img.getImage(), text = '')
        self.environment_label.pack()
        ##bar de progression
        self.reel_bar = ctk.CTkProgressBar(self.center_panel, 
                                            width=220, height=14, corner_radius=0,
                                            fg_color="#dee6ed", progress_color="#66ce7f")
        self.reel_bar.pack(padx = 10, pady = 10)
        self.reel_bar.set(0)
        ##bouton de pêche
        self.fish_button = ctk.CTkButton(self.center_panel, 
                                         text = 'Lancer la ligne', 
                                         font = ('ariel',13, 'bold'),
                                         command = self.on_fishing,
                                         height=45,
                                         width=220,
                                         corner_radius=20,
                                         fg_color="#dee6ed",
                                         text_color="#000000",
                                         text_color_disabled="#000000"
                                         )
        self.fish_button.pack(padx = 10, 
                              pady = 10,
                              expand = True, 
                              ipadx = 10, 
                              ipady = 10)
        self.fishing_timer = None

        
        


    #######################################
    #Colonne de droite, détails du poisson#
    #######################################
    def create_right_panel(self):
        self.right_panel = ctk.CTkFrame(self.main_container, fg_color="#dee6ed", corner_radius=10)
        self.right_panel.grid(row = 0, column = 2, sticky = 'nsew', pady = 10, padx = 10)

        label_selec = ctk.CTkLabel(self.right_panel, text = 'Sélection :')
        label_selec.pack(pady = 5)

        self.label_fish_name =ctk.CTkLabel(self.right_panel, text = "Aucun")
        self.label_fish_name.pack(pady = 5)

        self.frame_fish_image = ctk.CTkFrame(self.right_panel, height=150, width=150, 
                                             border_color="#9fb498", border_width=2, corner_radius=0)
        self.frame_fish_image.pack(pady = 5)

        fish_image = ImageConfig(r"assets/NoSelection.jpg",r"assets/NoSelection.jpg", 150,150)
        self.label_fish_image = ctk.CTkLabel(self.frame_fish_image, 
                                             image=fish_image.getImage(),
                                             text = '')
        self.label_fish_image.pack(anchor = 'center',padx = 2, pady = 2)

        self.label_rarity = ctk.CTkLabel(self.right_panel,text = 'N/A')
        self.label_rarity.pack(pady = 5)

        label_desc = ctk.CTkLabel(self.right_panel, text = 'Description :')
        label_desc.pack(pady = 5)

        self.label_fish_desc = ctk.CTkLabel(self.right_panel,text = 'Aucun poisson de sélectionné!', wraplength = 180)
        self.label_fish_desc.pack(pady = 5)

        label_inventory = ctk.CTkLabel(self.right_panel,text = 'Inventaire :')
        label_inventory.pack(pady = 5,padx = 10, anchor = 'w')

        self.inventory_frame_scroll = ctk.CTkScrollableFrame(self.right_panel)
        self.inventory_frame_scroll.pack(pady=5, padx = 10, expand = True, fill = 'both')

        self.current_selected_name = None

    

    #Pour avoir les statistiques
    def create_stats_panel(self, enviro):
        #au cas où il passe d'un environnement à un autre
        if hasattr(self, 'stats_container') and self.stats_container.winfo_exists():
            self.stats_container.destroy() 
    
        self.stats_container = ctk.CTkFrame(self, fg_color="#9fb498")
                    
        if hasattr(self, 'enviro_container') and self.enviro_container.winfo_exists():
            self.enviro_container.destroy() 
        if hasattr(self, 'main_container') and self.main_container.winfo_exists():
            self.main_container.forget() 
            
        self.stats_container.pack(expand=True, fill="both", padx=10, pady=5)
    
        #stats du joueur
        if enviro == "Tous":
            self.master.user.setNbFishStats(self.master.user.getUserNbFishTotal())
            self.master.user.setNbTrashStats(self.master.user.getUserNbTrashTotal())
        else:
            self.master.user.setNbFishStats(self.master.user.getUserNbFishEnviro(enviro))
            self.master.user.setNbTrashStats(self.master.user.getUserNbTrashEnviro(enviro))
        
    
        #liste des poissons différents attrapés
        found_fishes = []

        if enviro == "Tous":
            for x in self.master.user.inventoryTotal:
                if x.isFish and x.name not in found_fishes:
                    found_fishes.append(x.name)
        
        elif enviro == "Tanganyika":
            for x in self.master.user.inventoryTanganyika:
                if x.isFish and x.name not in found_fishes:
                    found_fishes.append(x.name)

        elif enviro == "Amazone":
            for x in self.master.user.inventoryAmazone:
                if x.isFish and x.name not in found_fishes:
                    found_fishes.append(x.name)

        elif enviro == "Taïwan":
            for x in self.master.user.inventoryTaïwan:
                if x.isFish and x.name not in found_fishes:
                    found_fishes.append(x.name)
        

        total_fishes = 0
        if enviro == "Tous":
            total_fishes = len(self.master.data.getFishNameList())
        else:
            total_fishes = len(self.master.data.getEnviroFishNameList(enviro))
        
        found = len(found_fishes)
        left = total_fishes-found

        if total_fishes == 0:
            self.master.user.setNbPercentageCompletionStats(0)
        else:
            self.master.user.setNbPercentageCompletionStats(found/total_fishes*100)
    
        #creation des graphiques
        fig = plt.figure(figsize=(7, 3.5), facecolor="#9fb498")
    
        # graphique 1 - Total des prises
        ax1 = plt.subplot(1, 2, 1)
        ax1.set_facecolor("#dee6ed")
        ax1.bar(["Poissons", "Déchets"], [self.master.user.getNbFishStats(), self.master.user.getNbTrashStats()], color=["#66ce7f", "#a0816c"])
        ax1.set_title("Total des prises")
        #force que ce soit des entiers pour l'axe des y
        ax1.yaxis.get_major_locator().set_params(integer=True)
    
        #graphique 2 -Carnet de pêche
        ax2 = plt.subplot(1, 2, 2)
        ax2.set_facecolor("#9fb498")
        if total_fishes > 0:
            ax2.pie([found, left], labels=["Trouvés", "Restants"], autopct="%1.0f%%", colors=["#66ce7f", "#dee6ed"], startangle=90)
            ax2.set_title("Carnet de pêche")
    
        plt.tight_layout()
    
        canvas = FigureCanvasTkAgg(fig, master=self.stats_container)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both", padx=10, pady=10)

        self.master.user.setUserSelectedEnviroStats(enviro)

        self.export_button = ctk.CTkButton(self.stats_container, text = 'Exporter ces statistiques', font = ('ariel',13, 'bold'),
                                                command = self.on_exportStats, height=40, width=200, corner_radius=20,
                                                fg_color="#dee6ed", text_color="#000000", text_color_disabled="#000000")
        self.export_button.place(x = 10, y = 10)
        


    #visuel de Environnement
    def create_enviro_panel(self):
        self.enviro_left_panel = ctk.CTkFrame(self.enviro_container,fg_color="#dee6ed", width=275, height=525, corner_radius=10)
        self.enviro_left_panel.place(x=695, y=10)

        label_selec = ctk.CTkLabel(self.enviro_left_panel, text = 'Sélection :')
        label_selec.place(x=110, y=6)
        
        self.label_enviro_name =ctk.CTkLabel(self.enviro_left_panel, text = "Aucun")
        self.label_enviro_name.place(x=120, y=45)
        
        self.frame_enviro_image = ctk.CTkFrame(self.enviro_left_panel, height=150, width=150, 
                                             border_color="#9fb498", border_width=2, corner_radius=0)
        self.frame_enviro_image.place(x=63, y=80)
        
        enviro_image = ImageConfig(r"assets/NoSelectEnviro.png",r"assets/NoSelectEnviro.png", 150, 150)
        self.label_enviro_image = ctk.CTkLabel(self.frame_enviro_image, image=enviro_image.getImage(), text = '')
        self.label_enviro_image.place(x=1, y=1)
        
        label_desc = ctk.CTkLabel(self.enviro_left_panel, text = 'Description :')
        label_desc.place(x=100, y=250)
        
        self.label_enviro_desc = ctk.CTkLabel(self.enviro_left_panel,text = 'Aucun environnement de sélectionné!', wraplength = 180)
        self.label_enviro_desc.place(x=68, y=300)

        #pour les info de l'utilisateur
        self.enviro_user_panel = ctk.CTkFrame(self.enviro_container,fg_color="#dee6ed", width=255, height=80)
        self.enviro_user_panel.pack_propagate(False)
        self.enviro_user_panel.pack(anchor = 'nw', pady = 10, padx = 10)

        self.enviro_name_label = ctk.CTkLabel(self.enviro_user_panel, text = self.master.user.getUserName(), font=("arial", 21, 'bold'), wraplength=200)
        self.enviro_name_label.pack(pady = 10, side = 'left', padx = 20)

        self.enviro_name_label = ctk.CTkLabel(self.enviro_user_panel, text = f'Niveau : {self.master.user.getUserLevel()}')
        self.enviro_name_label.pack(pady = 9, anchor = 'e', padx = 20)

        self.enviro_fish_label = ctk.CTkLabel(self.enviro_user_panel, text = f'Poissons total : {self.master.user.getUserNbFishTotal()}')
        self.enviro_fish_label.pack(pady = 0, anchor = 'e', padx = 20)
        #self.enviro_fish_label.place(x=137, y=40)

        #pour instruction
        self.enviro_instru_panel = ctk.CTkFrame(self.enviro_container,fg_color="#dee6ed", width=355, height=80)
        self.enviro_instru_panel.pack_propagate(False)
        self.enviro_instru_panel.place(x=300, y=10)

        self.enviro_instru_label = ctk.CTkLabel(self.enviro_instru_panel, text = f'Choisir un environnement', font=("arial", 21, 'bold'))
        self.enviro_instru_label.place(x=45, y=25)

        #bouton Tanganyika
        self.Tanganyika_button = ctk.CTkButton(self.enviro_container, text = 'Lac Tanganyika                                  ', 
                                                font = ('ariel', 20, 'bold'), command = self.on_Tanganyika_info, height=137, width=650, corner_radius=20,
                                                fg_color="#dee6ed", text_color="#000000", text_color_disabled="#000000")
        self.Tanganyika_button.place(x=10, y=100)

        path = f"assets/Lac Tanganyika.png"
        Tanganyika_image = ImageConfig(path, path, 100, 100)
        Tanganyika_image_label = ctk.CTkLabel(self.enviro_container, image = Tanganyika_image.getImage(), text = '')
        Tanganyika_image_label.place(x=40, y=118)

        self.Tanganyika_percentage_bar = ctk.CTkProgressBar(self.enviro_container, width=220, height=14, corner_radius=0,fg_color="#d3d3d3", progress_color="#66ce7f")
        self.Tanganyika_percentage_bar.place(x=350, y=163)

        Tanganyika_found_fishes = []
        for x in self.master.user.inventoryTanganyika:
            if x.isFish and x.name not in Tanganyika_found_fishes:
                Tanganyika_found_fishes.append(x.name)
                
        Tanganyika_total_fishes = len(self.master.data.getEnviroFishNameList("Tanganyika"))
        Tanganyika_found = len(Tanganyika_found_fishes)
        
        if Tanganyika_total_fishes == 0:
            Tanganyika_percentage = 0
        else:
            Tanganyika_percentage = Tanganyika_found/Tanganyika_total_fishes

        self.Tanganyika_percentage_bar.set(Tanganyika_percentage)

        self.Tanganyika_percentage_label = ctk.CTkLabel(self.enviro_container, text = f'{int(Tanganyika_percentage*100)} %', font = ('ariel', 20, 'bold'), fg_color="#dee6ed")
        self.Tanganyika_percentage_label.place(x=590, y=156)

        #bouton Amazone
        self.Amazone_button = ctk.CTkButton(self.enviro_container, text = 'Amazone                                             ', 
                                                font = ('ariel', 20, 'bold'), command = self.on_Amazone_info, height=137, width=650, corner_radius=20,
                                                fg_color="#dee6ed", text_color="#000000", text_color_disabled="#000000")
        self.Amazone_button.place(x=10, y=250)

        path = f"assets/Amazone.png"
        Amazone_image = ImageConfig(path, path, 100, 100)
        Amazone_image_label = ctk.CTkLabel(self.enviro_container, image = Amazone_image.getImage(), text = '')
        Amazone_image_label.place(x=40, y=268)

        #si débloquer ou pas
        if self.master.user.getUserLevel() >= 3:
            self.Amazone_percentage_bar = ctk.CTkProgressBar(self.enviro_container, width=220, height=14, corner_radius=0,fg_color="#d3d3d3", progress_color="#66ce7f")
            self.Amazone_percentage_bar.place(x=350, y=313)
        
            Amazone_found_fishes = []
            for x in self.master.user.inventoryAmazone:
                if x.isFish and x.name not in Amazone_found_fishes:
                    Amazone_found_fishes.append(x.name)
                        
            Amazone_total_fishes = len(self.master.data.getEnviroFishNameList("Amazone"))
            Amazone_found = len(Amazone_found_fishes)
                
            if Amazone_total_fishes == 0:
                Amazone_percentage = 0
            else:
                Amazone_percentage = Amazone_found/Amazone_total_fishes
        
            self.Amazone_percentage_bar.set(Amazone_percentage)
        
            self.Amazone_percentage_label = ctk.CTkLabel(self.enviro_container, text = f'{int(Amazone_percentage*100)} %', font = ('ariel', 20, 'bold'), fg_color="#dee6ed")
            self.Amazone_percentage_label.place(x=590, y=306)
        else:
            self.Amazone_info_label = ctk.CTkLabel(self.enviro_container, text = 'Débloquer au niveau 3', font = ('ariel', 20, 'bold'), fg_color="#dee6ed")
            self.Amazone_info_label.place(x=390, y=306)


        #bouton Taïwan
        self.Taïwan_button = ctk.CTkButton(self.enviro_container, text = 'Taïwan                                                 ', 
                                                font = ('ariel', 20, 'bold'), command = self.on_Taïwan_info, height=137, width=650, corner_radius=20,
                                                fg_color="#dee6ed", text_color="#000000", text_color_disabled="#000000")
        self.Taïwan_button.place(x=10, y=400)

        path = f"assets/Taïwan.png"
        Taïwan_image = ImageConfig(path, path, 100, 100)
        Taïwan_image_label = ctk.CTkLabel(self.enviro_container, image = Taïwan_image.getImage(), text = '')
        Taïwan_image_label.place(x=40, y=418)

        #si débloquer ou pas
        if self.master.user.getUserLevel() >= 5:
            self.Taïwan_percentage_bar = ctk.CTkProgressBar(self.enviro_container, width=220, height=14, corner_radius=0,fg_color="#d3d3d3", progress_color="#66ce7f")
            self.Taïwan_percentage_bar.place(x=350, y=463)
        
            Taïwan_found_fishes = []
            for x in self.master.user.inventoryTaïwan:
                    if x.isFish and x.name not in Taïwan_found_fishes:
                        Taïwan_found_fishes.append(x.name)
                        
            Taïwan_total_fishes = len(self.master.data.getEnviroFishNameList("Taïwan"))
            Taïwan_found = len(Taïwan_found_fishes)
                
            if Taïwan_total_fishes == 0:
                Taïwan_percentage = 0
            else:
                Taïwan_percentage = Taïwan_found/Taïwan_total_fishes
        
            self.Taïwan_percentage_bar.set(Taïwan_percentage)
        
            self.Taïwan_percentage_label = ctk.CTkLabel(self.enviro_container, text = f'{int(Taïwan_percentage*100)} %', font = ('ariel', 20, 'bold'), fg_color="#dee6ed")
            self.Taïwan_percentage_label.place(x=590, y=456)
        else:
            self.Taïwan_info_label = ctk.CTkLabel(self.enviro_container, text = 'Débloquer au niveau 5', font = ('ariel', 20, 'bold'), fg_color="#dee6ed")
            self.Taïwan_info_label.place(x=390, y=456)


    #######################
    #Commandes des boutons#
    #######################
    def on_save(self):
        path = ctk.filedialog.asksaveasfilename(
            initialdir="saves", 
            initialfile="save.csv",
            defaultextension=".csv", 
            filetypes=[("Fichiers CSV", "*.csv")]
        )
        if path:
            saving = SavingSystem(self.master.user, path, self.master.data)
            saving.setUsername(self.master.user.getUserName())
            saving.setLevel(self.master.user.getUserLevel())
            saving.setInv(self.master.user.getUserInventoryTotal())
            saving.setSelectedEnviro(self.master.user.getUserSelectedEnviro())
            saving.savingToFile()
            print("Partie sauvegardée dans", path)

            

    def on_load(self):
        path = ctk.filedialog.askopenfilename(filetypes=[("Fichiers CSV", "*.csv")],
                                              initialdir="saves")
        if path:
            saving = SavingSystem(self.master.user, path, self.master.data)
            saving.loadingFromCsv(path)
            self.refresh()
            print("Partie chargée depuis", path)

    def refresh(self):
        #met a jour le ui
        self.user_name_label.configure(text = self.master.user.getUserName())
        self.user_level_label.configure(text = f'Niveau : {self.master.user.getUserLevel()}')
        self.user_fish_label.configure(text = f'Poissons total: {self.master.user.getUserNbFishTotal()}')

        image_path = ""
        if self.master.user.getUserSelectedEnviro() == "Tanganyika": 
            self.environment_name_label.configure(text = "Lac Tanganyika")
            image_path = "assets/Lac Tanganyika.png"
        elif self.master.user.getUserSelectedEnviro() == "Amazone":
            self.environment_name_label.configure(text = "Amazone")
            image_path = "assets/Amazone.png"
        elif self.master.user.getUserSelectedEnviro() == "Taïwan":
            self.environment_name_label.configure(text = "Taïwan")
            image_path = "assets/Taïwan.png"

        environment_img = ImageConfig(image_path, image_path, 360, 360)
        self.environment_label.configure(image = environment_img.getImage())
        self.user_fishEnviro_label.configure(text = f'Poissons ici : {self.master.user.getUserNbFishEnviro(self.master.user.getUserSelectedEnviro())}')

        #refait la galerie de poissons
        for widget in self.gallery_frame_scroll.winfo_children():
            widget.destroy()

        current_row = 0
        current_column = 0
        
        self.gallery_dict = dict()
        for i in self.master.data.getEnviroFishNameList(self.master.user.getUserSelectedEnviro()):
            path = f"assets/{i}.png"
            current_fish_image = ImageConfig(path, path, 100, 100)
            current_button = ctk.CTkButton(self.gallery_frame_scroll, image=current_fish_image.getImage(), command = lambda i=i: self.selected_fish(i),
                                            border_color ="#66ce7f", border_width=0, text = '', fg_color="#dee6ed",
                                            height=100,width=100, hover_color="#fcf8f8", corner_radius=0)
            current_button.grid(pady = 5, padx = 5, row = current_row, column = current_column)
                    
            if not any(catch.name == i for catch in self.master.user.inventoryTotal) :
                original_img = Image.open(path)
        
                enhancer = ImageEnhance.Brightness(original_img)
                dark_img = enhancer.enhance(0.15)
        
                ctk_dark_img = ctk.CTkImage(light_image=dark_img, dark_image=dark_img, size=(100, 100))
        
                current_button.configure(image = ctk_dark_img)
        
        
            self.gallery_dict[i] = current_button
        
            if current_column == 0:
                current_column = 1
            else:
                current_column = 0
                current_row +=1


    def on_options(self):
        print("Bouton options cliqué")

    def on_stats(self, choice):
        self.enviro_btn.configure(text = 'Environnements', command = self.on_enviro)

        if choice == 'Pour tout':
            self.create_stats_panel('Tous')
        elif choice == 'Pour Lac Tanganyika':
            self.create_stats_panel('Tanganyika')
        elif choice == 'Pour Amazone':
            self.create_stats_panel('Amazone')
        elif choice == 'Pour Taïwan':
            self.create_stats_panel('Taïwan')
        elif choice == 'Retourner':
            self.on_return_fishing()

    def on_exportStats(self):
        path = ctk.filedialog.asksaveasfilename(
            initialdir="saves", 
            initialfile="statistiques.csv",
            defaultextension=".csv", 
            filetypes=[("Fichiers CSV", "*.csv")]
        )
        if path:
            saving = SavingSystem(self.master.user, path, self.master.data)
            saving.setNbFish(self.master.user.getNbFishStats())
            saving.setNbTrash(self.master.user.getNbTrashStats())
            saving.setNbPercentageCompletion(self.master.user.getNbPercentageCompletionStats())
            saving.savingStats(self.master.user.getUserSelectedEnviroStats())
            print("Statistiques sauvegardées dans", path)


    def on_enviro(self):
    
        self.enviro_btn.configure(text = 'Retourner', command = self.on_return_fishing)
        self.stats_menu.set('Statistiques du jeu')
    
        self.enviro_container = ctk.CTkFrame(self, fg_color="#9fb498")

        if hasattr(self, 'stats_container') and self.stats_container.winfo_exists():
            self.stats_container.destroy() 
        if hasattr(self, 'main_container') and self.main_container.winfo_exists():
            self.main_container.forget() 

        self.enviro_container.pack(expand=True, fill="both", padx=10, pady=5)
    
        self.create_enviro_panel()



    def on_return_fishing(self):
        plt.close('all') 
        if hasattr(self, 'stats_container') and self.stats_container.winfo_exists():
            self.stats_container.destroy() 
        if hasattr(self, 'enviro_container') and self.enviro_container.winfo_exists():
            self.enviro_container.destroy() 

        self.stats_menu.set('Statistiques du jeu')
        self.enviro_btn.configure(text = 'Environnements', command = self.on_enviro)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=5)

    def on_return(self):
        
        #arrete le timer s'il roulait encore
        if self.fishing_timer is not None:
            self.fishing_timer.stop()
        if hasattr(self, 'escape_job'):
            self.after_cancel(self.escape_job)

        # Revient à l'écran titre
        self.master.show_frame(TitleScreen)

    def selected_fish(self,fish_name):

            self.current_selected_name = fish_name

            for i in self.gallery_dict.values():
                i.configure(border_width = 0)
            print(fish_name)
            #ajouter une bordure verte
            self.gallery_dict[fish_name].configure(border_width = 5)

            is_caught = any(catch.name == fish_name for catch in self.master.user.inventoryTotal)

            if is_caught:
                self.modify_desc_fish(fish_name)
                self.modify_inventory_list(fish_name)
            else:
                self.modify_desc_fish_hidden(fish_name)

    def modify_desc_fish_hidden(self, fish_name):

            self.label_fish_name.configure(text = "???")

            self.label_fish_desc.configure(text = "Vous n'avez pas encore attrapé ce poisson")

            self.label_rarity.configure(text = '???')

            path = f"assets/{fish_name}.png"
            original_img = Image.open(path)

            enhancer = ImageEnhance.Brightness(original_img)
            dark_img = enhancer.enhance(0.15)

            ctk_dark_img = ctk.CTkImage(light_image=dark_img, 
                                            dark_image=dark_img, 
                                            size=(150, 150))
            
            self.label_fish_image.configure(image = ctk_dark_img)

            for widget in self.inventory_frame_scroll.winfo_children():
                        widget.destroy()
            
    def modify_desc_fish(self, fish_name):

            self.label_fish_name.configure(text = fish_name)

            list_fish = self.master.data.getFishSpecificStatsList(fish_name).copy()

            self.label_fish_desc.configure(text = list_fish[-3])

            self.label_rarity.configure(text = list_fish[-2])

            path = f"assets/{fish_name}.png"
            fish_image = ImageConfig(path, path, 150, 150)
            self.label_fish_image.configure(image = fish_image.getImage())

    def modify_inventory_list(self, fish_name):

        #nettoie toute l'information qu'il y avait avant
        for widget in self.inventory_frame_scroll.winfo_children():
            widget.destroy()
        #on ajoute les bonnes informations (les poissons)
        for x in self.master.user.inventoryTotal:
                if x.name == fish_name:

                    #si le poid est petit, on le change en g
                    if x.weight < 1.0:
                        label = ctk.CTkLabel(self.inventory_frame_scroll, text = f"• {x.size:.1f} cm, {int(x.weight * 1000)} g")
                    else:
                        label = ctk.CTkLabel(self.inventory_frame_scroll, text = f"• {x.size:.1f} cm, {x.weight:.2f} kg")

                    label.pack(pady = 5, padx = 10, anchor = 'w')

    def on_fishing(self):
        #je n'ai pas pu implémenter entièrement fishing de khadija puisqu'elle n'est pas completement fonctionnelle et la remise est bientot
        if self.fishing_timer != None:
            self.fishing_timer.autoDestruct()
        self.fishing_timer = None

        #génère un catch 
        self.current_catch = Catch(self.master.data, self.master.user.getUserSelectedEnviro())

        #temps d'attente selon la rareté
        sec = self.current_catch.getTimeWaiting()
        if sec <= 0:
            sec = 4
        wait_time = sec * 1000

        #clics selon la rareté
        self.clicks_total = self.current_catch.getNbClicks()
        if self.clicks_total <= 0:
            self.clicks_total = 10
        self.clicks_left = self.clicks_total

        self.fish_button.configure(text = "Patientez...", state = 'disabled')
        self.after(wait_time, self.start_bite)


    def start_bite(self):
        #temps pour pêcher selon le catch
        sec_to_catch = self.current_catch.getTimeFishing()
        if sec_to_catch <= 0:
            sec_to_catch = 10

        self.fishing_timer = Timer(self.header_frame, sec_to_catch)
        self.fishing_timer.updateTimerWithPrint()
        self.escape_job = self.after(sec_to_catch * 1000, self.on_escaped)

        self.fish_button.configure(
            text = "Ça mord! Cliquez vite!", 
            state = 'normal',
            command = self.on_reel_click
        )


    def on_reel_click(self):
        self.clicks_left -= 1
        self.fish_button.configure(text = f"({self.clicks_left} clics restants)")
        
        ratio = (self.clicks_total - self.clicks_left) / self.clicks_total
        self.reel_bar.set(ratio)

        if self.clicks_left <= 0:
            self.fish_button.configure(command=None, state = "disabled")    
            if self.fishing_timer != None:
                self.fishing_timer.stop()
            self.after_cancel(self.escape_job)

            self.master.user.updateInventory(self.current_catch)

            if self.current_catch.isFish:
                path = f"assets/{self.current_catch.name}.png"
                current_fish_image = ImageConfig(path, path, 100, 100)
                self.gallery_dict[self.current_catch.name].configure(image = current_fish_image.getImage())

            self.user_fish_label.configure(text = f'Poissons total : {self.master.user.getUserNbFishTotal()}')
            self.user_fishEnviro_label.configure(text = f'Poissons ici : {self.master.user.getUserNbFishEnviro(self.master.user.getUserSelectedEnviro())}')
            
            if self.master.user.isLeveledUp():
                self.user_level_label.configure(text = f'Niveau : {self.master.user.getUserLevel()}')
                if self.master.user.getUserLevel() == 3 or self.master.user.getUserLevel() == 5:
                    self.after(4000, self.show_update_enviro)

            if self.current_catch.name == self.current_selected_name:
                self.modify_inventory_list(self.current_catch.name)

            if self.current_catch.isFish:
                self.fish_button.configure(text = f"Poisson attrapé!\n{self.current_catch.name}", fg_color="#69F0C1")
                self.show_catched_fish()
            else:
                self.fish_button.configure(text = f"Déchet repêché...\n{self.current_catch.name}", fg_color="#949A31")
            self.after(3000, self.normal_fish_button)

    def on_escaped(self):
        if self.clicks_left > 0:
            self.fish_button.configure(text = "Le poisson s'est échappé...", state = 'disabled')
            self.after(3000, self.normal_fish_button)           

            
    def show_catched_fish(self):
        show_fish_frame = ctk.CTkFrame(self.center_panel,
                                       height=200,width=200,
                                        border_color="#FFFFFF",
                                        border_width=5,
                                       corner_radius=0)
        
        show_fish_frame.place(relx=0.5, rely=0.42, anchor='center')

        path = f"assets/{self.current_catch.name}.png"
        current_fish_image = ImageConfig(path,path,200,200) 
        show_fish_label = ctk.CTkLabel(show_fish_frame,
                                       image = current_fish_image.getImage(),
                                       text = '')
        show_fish_label.pack(anchor = 'center', padx = 5, pady = 5)

        self.after(3*1000, show_fish_frame.place_forget) 

            
    def normal_fish_button(self):
        self.fish_button.configure(text = 'Lancer la ligne', 
                                    font = ('ariel',13, 'bold'),
                                    command = self.on_fishing,
                                    state = 'normal',
                                    fg_color="#dee6ed")
        self.reel_bar.set(0)

        
    def show_update_enviro(self):
        if self.master.user.getUserLevel() == 3:
            path = f"assets/Amazone.png"
            imageText = f'Amazone maintenant disponible !'
        elif self.master.user.getUserLevel() == 5:
            path = f"assets/Taïwan.png"
            imageText = f'Taïwan maintenant disponible !'

        enviro_image = ctk.CTkFrame(self.center_panel, height=200, width=200, border_color="#FFFFFF", border_width=5, corner_radius=0)          
        enviro_image.place(relx=0.5, rely=0.42, anchor='center')
        
        imageEnviro = ImageConfig(path,path,200,200) 
        show_image = ctk.CTkLabel(enviro_image, image = imageEnviro.getImage(), text = '')
        show_image.pack(anchor = 'center', padx = 5, pady = 5)
        
        enviro_info_panel = ctk.CTkFrame(self.center_panel,fg_color="#dee6ed", width=350, height=50)
        enviro_info_panel.place(x=29, y=340)
        
        enviro_info_label = ctk.CTkLabel(enviro_info_panel, text = imageText, font=("arial", 21, 'bold'))
        enviro_info_label.place(relx=0.5, rely=0.5, anchor="center")

        self.after(3500, enviro_image.place_forget)
        self.after(3500, enviro_info_panel.place_forget) 


    def on_Tanganyika_info(self):
        self.label_enviro_name.configure(text = "Lac Tanganyika")
        self.label_enviro_name.place(x=92, y=45)

        if hasattr(self, 'Amazone_select_button') and self.Amazone_select_button.winfo_exists():
            self.Amazone_select_button.destroy()
        if hasattr(self, 'Taïwan_select_button') and self.Taïwan_select_button.winfo_exists():
            self.Taïwan_select_button.destroy()
        
        self.label_enviro_desc.configure(text = f"Deuxième plus grand lac d'Afrique, le Tanganyika est considéré comme l'une des écorégions d'eau douce majeures de la planète. On compte plus de 300 espèces décrites dont près de 95% sont endémiques.")
        self.label_enviro_desc.place(x=50, y=300)
        
        path = f"assets/Lac Tanganyika.png"
        enviro_image = ImageConfig(path, path, 150, 150)
        self.label_enviro_image.configure(image = enviro_image.getImage())

        self.Tanganyika_select_button = ctk.CTkButton(self.enviro_left_panel, text = 'Sélectionner', command = self.on_select_Tanganyika, font = ('ariel', 16),
                                                      height=35, width=220, fg_color="#5297A8", hover_color="#3773a3", corner_radius=8)
        self.Tanganyika_select_button.place(x=30, y=470)


    def on_Amazone_info(self):
        self.label_enviro_name.configure(text = "Amazone")
        self.label_enviro_name.place(x=111, y=45)

        path = f"assets/Amazone.png"
        enviro_image = ImageConfig(path, path, 150, 150)
        self.label_enviro_image.configure(image = enviro_image.getImage())

        if hasattr(self, 'Tanganyika_select_button') and self.Tanganyika_select_button.winfo_exists():
            self.Tanganyika_select_button.destroy()
        if hasattr(self, 'Taïwan_select_button') and self.Taïwan_select_button.winfo_exists():
            self.Taïwan_select_button.destroy()
        
        if self.master.user.getUserLevel() >= 3:
            
            self.label_enviro_desc.configure(text = f"Se disputant le titre du plus grand fleuve au monde avec le Nil, l'Amazone contient environ le quart de toutes les espèces animales répertoriées sur la planète et bien d'autres encore qui restent à identifier.")
            self.label_enviro_desc.place(x=50, y=300)
    
            self.Amazone_select_button = ctk.CTkButton(self.enviro_left_panel, text = 'Sélectionner', command = self.on_select_Amazone, font = ('ariel', 16),
                                                          height=35, width=220, fg_color="#5297A8", hover_color="#3773a3", corner_radius=8)
            self.Amazone_select_button.place(x=30, y=470)

        else:
            self.label_enviro_desc.configure(text = f"???")
            self.label_enviro_desc.place(x=120, y=300)


    def on_Taïwan_info(self):
        self.label_enviro_name.configure(text = "Taïwan")
        self.label_enviro_name.place(x=115, y=45)
        
        path = f"assets/Taïwan.png"
        enviro_image = ImageConfig(path, path, 150, 150)
        self.label_enviro_image.configure(image = enviro_image.getImage())
        
        if hasattr(self, 'Tanganyika_select_button') and self.Tanganyika_select_button.winfo_exists():
            self.Tanganyika_select_button.destroy()
        if hasattr(self, 'Amazone_select_button') and self.Amazone_select_button.winfo_exists():
            self.Amazone_select_button.destroy()
                
        if self.master.user.getUserLevel() >= 5:
                    
            self.label_enviro_desc.configure(text = f"Taïwan abrite plus de 3 400 espèces de poissons, ce qui représente environ 10% de toutes les espèces connues sur la planète. Il y a plus de 70 espèces de poissons d'eau douce endémiques.")
            self.label_enviro_desc.place(x=50, y=300)
            
            self.Taïwan_select_button = ctk.CTkButton(self.enviro_left_panel, text = 'Sélectionner', command = self.on_select_Taïwan, font = ('ariel', 16),
                                                          height=35, width=220, fg_color="#5297A8", hover_color="#3773a3", corner_radius=8)
            self.Taïwan_select_button.place(x=30, y=470)
        
        else:
            self.label_enviro_desc.configure(text = f"???")
            self.label_enviro_desc.place(x=120, y=300)


    def on_select_Tanganyika(self):
        self.master.user.setUserSelectedEnviro("Tanganyika")
        self.refresh()
        self.on_return_fishing()

    def on_select_Amazone(self):
        self.master.user.setUserSelectedEnviro("Amazone")
        self.refresh()
        self.on_return_fishing()

    def on_select_Taïwan(self):
        self.master.user.setUserSelectedEnviro("Taïwan")
        self.refresh()
        self.on_return_fishing()
        


class CreditScreen(ctk.CTkFrame):
    def __init__(self,master):

        super().__init__(master)

        self.scroll_frame = ctk.CTkScrollableFrame(self)
        self.scroll_frame.pack(expand = True, fill = 'both')

        self.label = ctk.CTkLabel(self.scroll_frame, text = 'Crédits', font = ('ariel', 24, 'bold'))
        self.label.pack(pady = 20)

        
        by_label = ctk.CTkLabel(
            self.scroll_frame, 
            text="Projet créé par :", 
            font=("arial", 16, 'bold')
        )
        by_label.pack(pady=10)

        self.names = ctk.CTkLabel(
            self.scroll_frame, 
            text="Amanda Lidia Pulache,\nKhadija Abid et\nÉmilie Ouellet", 
            font=("arial", 16)
        )
        self.names.pack(pady=10)
        context_label = ctk.CTkLabel(
            self.scroll_frame, 
            text="Dans le contexte du cours", 
            font=("arial", 16, 'bold')
        )
        context_label.pack(pady=10)

        context_info_label = ctk.CTkLabel(
            self.scroll_frame, 
            text="420-SF3-RE\nDÉVELOPPEMENT D'APPLICATIONS DANS\nUN ENVIRONNEMENT GRAPHIQUE\ngroupe 02231", 
            font=("arial", 16)
        )
        context_info_label.pack(pady=10)

        due_label = ctk.CTkLabel(
            self.scroll_frame, 
            text="Pour", 
            font=("arial", 16, 'bold')
        )
        due_label.pack(pady=10)

        due_info_label = ctk.CTkLabel(
            self.scroll_frame, 
            text="Ala Antabli\n16 novembre 2026", 
            font=("arial", 16)
        )
        due_info_label.pack(pady=10)

        source_label = ctk.CTkLabel(
            self.scroll_frame, 
            text=". . .\n\nSources bibliographiques & techniques :", 
            font=("arial", 18, 'bold')
        )
        source_label.pack(pady=(15, 10))

        sources_text = (
            "\n• Gouvernement de l'Ontario (Guides et fiches fauniques)\n"
            "  - Guide de pêche : https://files.ontario.ca/environment-and-energy/fishing/198234.pdf\n"
            "  - Grand brochet : https://www.ontario.ca/fr/page/grand-brochet\n"
            "  - Achigan à petite bouche : https://www.ontario.ca/fr/page/achigan-petite-bouche\n"
            "  - Perchaude : https://www.ontario.ca/fr/page/perchaude\n"
            "  - Crapet arlequin : https://www.ontario.ca/fr/page/crapet-arlequin\n"
            "  - Crapet de roche : https://www.ontario.ca/fr/page/crapet-de-roche\n\n"
            "• Gouvernement du Québec (Faune et ressources naturelles)\n"
            "  - Doré jaune : https://www.quebec.ca/agriculture-environnement-et-ressources-naturelles/faune/animaux-sauvages-quebec/fiches-especes-fauniques/dore-jaune\n"
            "  - Crapet-soleil : https://www.quebec.ca/agriculture-environnement-et-ressources-naturelles/faune/animaux-sauvages-quebec/fiches-especes-fauniques/crapet-soleil\n\n"
            "• Gouvernement du Canada (Pêches et Océans)\n"
            "  - Profil du grand brochet : https://www.dfo-mpo.gc.ca/species-especes/profiles-profils/northernpike-grandbrochet-fra.html\n\n"
            "• Fishipedia (Encyclopédie des poissons d'eau douce)\n"
            "  - Poissons de lac : https://www.fishipedia.fr/fr/poissons/biotopes/lac?pg=4\n\n"
            "• Aquareap\n"
            "  - Acapoeta tanganicae : https://aquareap.com/fish/acapoeta-tanganicae\n\n"
            "• Wikipedia\n"
            "  - Catfish : https://en.wikipedia.org/wiki/Catfish\n\n"
            "• Outils de génération & Références de code\n"
            "  - Random Object Generator : https://perchance.org/object\n"
            "  - GeeksforGeeks (Intégration Matplotlib Tkinter) : https://www.geeksforgeeks.org/python/how-to-embed-matplotlib-charts-in-tkinter-gui/"
        )

        sources_name_label = ctk.CTkLabel(
            self.scroll_frame, 
            text=sources_text, 
            font=("arial", 12),
            justify="left",
            wraplength=850
        )
        sources_name_label.pack(pady=10, padx=20)

        

        # Bouton pour revenir au menu principal
        self.back_btn = ctk.CTkButton(self.scroll_frame, text="Retour", command=self.back)
        self.back_btn.pack(pady=20)

    def back(self):
        self.master.show_frame(TitleScreen)




        


class MainApp(ctk.CTk):
    def __init__(self):
        #j'initialise mes attributs et je créer la fenêtre
        super().__init__()
        ctk.set_appearance_mode("Light")

        self.window_width = 1000
        self.window_height = 600
        self.center_window()

        self.title("Fish le poisson")
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.user = User()
        self.data = Data(r"assets/newFishes.csv")
        
        self.current_frame = None
        self.show_frame(TitleScreen)

    def center_window(self):
        #permet que la fenêtre se trouve exactement au milieu de l'écran

        #taille de l'écran de l'utilisateur
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        #trouver les coordos de la position du centre de l'écran
        x = int((screen_width-self.window_width)/2)
        y = int((screen_height-self.window_height)/2)

        #on créer le fenetre avec les bonnes informations!
        self.geometry(f"{self.window_width}x{self.window_height}+{x}+{y}")
        #afin que ses dimensions restent les memes
        self.resizable(False, False)


    def show_frame(self, frame_class):
        #Méthode pour changer d'écran facilement

        #si l'écran est toujours existant
        if self.current_frame is not None:
            self.current_frame.destroy()

        self.current_frame = frame_class(master = self)
        self.current_frame.pack(expand = True, fill = 'both')

    def on_closing(self):
        plt.close('all')
        self.destroy()
        sys.exit(0)


        
