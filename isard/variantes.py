"""Apartados que cambian de un piso a otro (sofá cama, box de parking, lavadoras y
pequeños electrodomésticos de otras marcas). Textos sacados de los libritos de abril.
Se aplican encima de los textos comunes de generar.py.
"""


def aplicar(code, d, F, h):
    C, P, UL, OL, AV, NOTE = h["C"], h["P"], h["UL"], h["OL"], h["AV"], h["NOTE"]
    T = TEXTOS[code]

    if "sofa" in d["apartamento"]:
        t = T["sofa"]
        F["sofa"] = (t[0], t[1], C("", P(t[2], t[4]) + NOTE(t[3])))

    if d.get("box"):
        t = T["box"]
        extra = t["cargador"] if d.get("cargador") else ""
        F["parking"] = (t["tit"], t["sub"].format(box=d["box"]),
            C(t["h1"], P(t["p1"].format(box=d["box"]) + extra) + UL(t["ul"])) +
            C(t["h2"], P(t["p2"])) +
            AV(t["av"], t["av2"]))

    if d["lavadora"] == "Whirlpool":
        t = T["whirlpool"]
        F["lavadora"] = (t[0], "Whirlpool",
            C(t[1], OL(t[2])) + C(t[3], UL(t[4])) + C(t[5], UL(t[6])))

    if d["lavadora"] == "AEG":
        t = T["aeg"]
        F["lavadora"] = (t["lav"][0], "AEG", C("", OL(t["lav"][1])) + C(t["lav"][2], UL(t["lav"][3])))
        F["secadora"] = (t["sec"][0], "AEG", C("", OL(t["sec"][1])) + C(t["sec"][2], UL(t["sec"][3])))

    t = T["termo"]
    tit, sub, cuerpo = F["calefaccion"]
    F["calefaccion"] = (tit, sub, cuerpo + C(t[0], P(t[1], t[2]) + OL(t[3])))

    marcas = d.get("marcas", {})
    for k, marca in marcas.items():
        tit, _, cuerpo = F[k]
        if k == "tostadora" and marca == "Moulinex":
            t = T["moulinex"]
            cuerpo = C("", OL(t[0])) + NOTE(t[1])
        if k == "batidora" and marca == "Vitamix":
            t = T["vitamix"]
            cuerpo = C("", OL(t))
        F[k] = (tit, marca, cuerpo)


TEXTOS = {
 "es": dict(
    termo=('El termostato', 'Tienes un termostato en cada habitación. Los dejamos bloqueados a unos 21 ºC. Si quieres otra temperatura, escríbenos y la cambiamos a distancia.', 'Si es muy tarde y no te contestamos, puedes cambiarla tú:', ['Mantén pulsado unos segundos el botón de información, hasta que desaparezca el candado.', 'Con + y − elige la temperatura.', 'Vuelve a pulsar el mismo botón para guardarla.']),
    sofa=("Sofá cama", "Cómo abrirlo",
          "Para abrirlo, tira del respaldo del sofá hacia ti.",
          "Si tienes dudas, escríbenos y te ayudamos.",
          "Las sábanas y el edredón del sofá cama están en un paquete dentro del armario de la habitación principal."),
    box=dict(tit="Parking", sub="Box nº {box}", h1="Tu box privado",
             p1="Box nº {box} en la planta -2. Usa solo tu box. El mando del parking está dentro del apartamento.",
             cargador=" Dentro tienes un cargador para coche eléctrico.",
             ul=["No dejes la puerta del garaje abierta.", "No aparques fuera del box ni en zonas comunes.", "Aparca el coche completamente dentro del box."],
             h2="Para salir", p2="Puedes salir sin el mando: pulsa el botón que hay en el lado izquierdo de la puerta del parking (lo enseñamos al final del vídeo del check-in).",
             av="Al irte, deja el mando dentro del apartamento", av2="Si se pierde, la sustitución cuesta 150 €."),
    whirlpool=("Lavadora-secadora", "Cómo ponerla",
               ["Pulsa ON/OFF para encenderla.", "Gira el selector hasta el programa que quieras.", "Pulsa START/PAUSE para empezar."],
               "Programas",
               ["<b>Lavar y secar</b>: Lavado y secado 90' o 45'.", "<b>Solo lavar</b>: Mixto, Blanco, Algodón, Eco 40-60, Delicado, Sintéticos, Lana, 20 ºC y Rápido 30'.",
                "<b>Otros</b>: Aclarado y centrifugado, Centrifugado y desagüe, y Vapor (Steam Refresh) para refrescar la ropa."],
               "Consejos", ["Para secar bien, no pases de 6 kg de ropa.", "Para el día a día, el Eco 40-60 lava bien y gasta poco."]),
    aeg=dict(lav=("Lavadora", ["Mete la ropa (máximo 8 kg).", "Pon detergente en el cajetín o una cápsula en el tambor.", "Cierra bien la puerta.", "Gira el selector hasta el programa.", "Pulsa Inicio/Pausa."],
                  "Qué programa usar", ["Eco 40-60: para casi todo.", "Algodón: ropa normal.", "20 min – 3 kg: lavado rápido.", "Delicados: ropa delicada."]),
             sec=("Secadora", ["Mete la ropa (máximo 8 kg) y cierra bien la puerta.", "Gira el selector hasta el programa.", "Si quieres, elige el nivel de secado (plancha, armario o extra).", "Pulsa Inicio/Pausa."],
                  "Consejos", ["Para gastar menos, usa Algodón Eco.", "Para que salga con menos arrugas, activa la opción Antiarrugas."])),
    moulinex=(["Enchúfala y pon el pan en las ranuras.", "Elige el tostado, del 1 al 6.", "Baja la palanca. El pan sale solo al terminar.", "Pulsa Stop si quieres pararla antes."],
              "Solo para pan, sin objetos de metal. Desenchúfala antes de limpiarla."),
    vitamix=["Pon la jarra en la base y añade primero los líquidos. Comprueba que la tapa está bien encajada.",
             "Enciende el interruptor del lateral y gira el mando empezando por la velocidad baja.",
             "Sube la velocidad poco a poco. Puedes añadir ingredientes por la abertura de la tapa.",
             "Al terminar, baja la velocidad y apágala. Para limpiarla, bátela 30 segundos con agua tibia y una gota de jabón."],
 ),
 "ca": dict(
    termo=('El termòstat', 'Tens un termòstat a cada habitació. Els deixem bloquejats a uns 21 ºC. Si vols una altra temperatura, escriu-nos i la canviem a distància.', 'Si és molt tard i no et responem, la pots canviar tu:', ["Mantén premut uns segons el botó d'informació, fins que desaparegui el cadenat.", 'Amb + i − tria la temperatura.', 'Torna a prémer el mateix botó per desar-la.']),
    sofa=("Sofà llit", "Com obrir-lo",
          "Per obrir-lo, estira el respatller del sofà cap a tu.",
          "Si tens dubtes, escriu-nos i t'ajudem.",
          "Els llençols i l'edredó del sofà llit són en un paquet dins de l'armari de l'habitació principal."),
    box=dict(tit="Pàrquing", sub="Box núm. {box}", h1="El teu box privat",
             p1="Box núm. {box} a la planta -2. Fes servir només el teu box. El comandament del pàrquing és dins de l'apartament.",
             cargador=" A dins tens un carregador per a cotxe elèctric.",
             ul=["No deixis la porta del garatge oberta.", "No aparquis fora del box ni a les zones comunes.", "Aparca el cotxe completament dins del box."],
             h2="Per sortir", p2="Pots sortir sense el comandament: prem el botó que hi ha al costat esquerre de la porta del pàrquing (ho ensenyem al final del vídeo del check-in).",
             av="Quan marxis, deixa el comandament dins de l'apartament", av2="Si es perd, la substitució costa 150 €."),
    whirlpool=("Rentadora-assecadora", "Com posar-la",
               ["Prem ON/OFF per engegar-la.", "Gira el selector fins al programa que vulguis.", "Prem START/PAUSE per començar."],
               "Programes",
               ["<b>Rentar i assecar</b>: Rentat i assecat 90' o 45'.", "<b>Només rentar</b>: Mixt, Blanc, Cotó, Eco 40-60, Delicat, Sintètics, Llana, 20 ºC i Ràpid 30'.",
                "<b>Altres</b>: Esbandit i centrifugat, Centrifugat i desguàs, i Vapor (Steam Refresh) per refrescar la roba."],
               "Consells", ["Per assecar bé, no passis de 6 kg de roba.", "Per al dia a dia, l'Eco 40-60 renta bé i gasta poc."]),
    aeg=dict(lav=("Rentadora", ["Posa-hi la roba (màxim 8 kg).", "Posa detergent al calaixet o una càpsula al tambor.", "Tanca bé la porta.", "Gira el selector fins al programa.", "Prem Inici/Pausa."],
                  "Quin programa fer servir", ["Eco 40-60: per a gairebé tot.", "Cotó: roba normal.", "20 min – 3 kg: rentat ràpid.", "Delicats: roba delicada."]),
             sec=("Assecadora", ["Posa-hi la roba (màxim 8 kg) i tanca bé la porta.", "Gira el selector fins al programa.", "Si vols, tria el nivell d'assecat (planxa, armari o extra).", "Prem Inici/Pausa."],
                  "Consells", ["Per gastar menys, fes servir Cotó Eco.", "Perquè surti amb menys arrugues, activa l'opció Antiarrugues."])),
    moulinex=(["Endolla-la i posa el pa a les ranures.", "Tria el torrat, de l'1 al 6.", "Abaixa la palanca. El pa surt sol quan acaba.", "Prem Stop si la vols aturar abans."],
              "Només per a pa, sense objectes de metall. Desendolla-la abans de netejar-la."),
    vitamix=["Posa la gerra a la base i afegeix primer els líquids. Comprova que la tapa està ben encaixada.",
             "Engega l'interruptor del lateral i gira el comandament començant per la velocitat baixa.",
             "Puja la velocitat a poc a poc. Pots afegir ingredients per l'obertura de la tapa.",
             "Quan acabis, abaixa la velocitat i apaga-la. Per netejar-la, bat-la 30 segons amb aigua tèbia i una gota de sabó."],
 ),
 "en": dict(
    termo=('The thermostat', "There's a thermostat in each room. We keep them locked at around 21 ºC. If you'd like a different temperature, message us and we'll change it remotely.", "If it's late and we don't reply, you can change it yourself:", ['Press and hold the information button for a few seconds, until the padlock disappears.', 'Use + and − to choose the temperature.', 'Press the same button again to save it.']),
    sofa=("Sofa bed", "How to open it",
          "To open it, pull the back of the sofa towards you.",
          "If you're not sure, just message us and we'll help.",
          "The sheets and duvet for the sofa bed are in a pack inside the wardrobe of the main bedroom."),
    box=dict(tit="Parking", sub="Garage no. {box}", h1="Your private garage",
             p1="Garage (box) no. {box} on floor -2. Please only use your own box. The parking remote is inside the apartment.",
             cargador=" There's an electric car charger inside.",
             ul=["Don't leave the garage door open.", "Don't park outside the box or in shared areas.", "Park the car fully inside the box."],
             h2="To drive out", p2="You can leave without the remote: press the button on the left-hand side of the parking door (we show it at the end of the check-in video).",
             av="When you leave, keep the remote inside the apartment", av2="If it gets lost, the replacement costs €150."),
    whirlpool=("Washer-dryer", "How to use it",
               ["Press ON/OFF to turn it on.", "Turn the dial to the programme you want.", "Press START/PAUSE to begin."],
               "Programmes",
               ["<b>Wash and dry</b>: Wash & Dry 90' or 45'.", "<b>Wash only</b>: Mixed, Whites, Cotton, Eco 40-60, Delicates, Synthetics, Wool, 20 ºC and Quick 30'.",
                "<b>Other</b>: Rinse & Spin, Spin & Drain, and Steam Refresh to freshen up clothes."],
               "Tips", ["For a good dry, don't load more than 6 kg.", "For everyday washing, Eco 40-60 cleans well and uses little energy."]),
    aeg=dict(lav=("Washing machine", ["Load the clothes (8 kg max).", "Add detergent to the drawer or a capsule in the drum.", "Close the door properly.", "Turn the dial to the programme.", "Press Start/Pause."],
                  "Which programme", ["Eco 40-60: for almost everything.", "Cotton: everyday clothes.", "20 min – 3 kg: quick wash.", "Delicates: delicate clothes."]),
             sec=("Tumble dryer", ["Load the clothes (8 kg max) and close the door properly.", "Turn the dial to the programme.", "If you like, choose the dryness level (iron, cupboard or extra).", "Press Start/Pause."],
                  "Tips", ["To save energy, use Cotton Eco.", "For fewer creases, turn on the Anti-crease option."])),
    moulinex=(["Plug it in and put the bread in the slots.", "Choose the browning level, from 1 to 6.", "Push the lever down. The bread pops up when it's done.", "Press Stop if you want to stop it earlier."],
              "Bread only, no metal objects. Unplug it before cleaning."),
    vitamix=["Put the jug on the base and add the liquids first. Make sure the lid is firmly in place.",
             "Switch it on at the side and turn the dial starting on a low speed.",
             "Increase the speed gradually. You can add ingredients through the opening in the lid.",
             "When you're done, lower the speed and switch it off. To clean it, blend warm water with a drop of soap for 30 seconds."],
 ),
 "fr": dict(
    termo=('Le thermostat', 'Il y a un thermostat dans chaque pièce. On les laisse verrouillés à environ 21 ºC. Pour une autre température, écris-nous et on la change à distance.', "S'il est tard et qu'on ne répond pas, tu peux la changer toi-même :", ["Maintiens le bouton d'information appuyé quelques secondes, jusqu'à ce que le cadenas disparaisse.", 'Choisis la température avec + et −.', "Appuie de nouveau sur le même bouton pour l'enregistrer."]),
    sofa=("Canapé-lit", "Comment l'ouvrir",
          "Pour l'ouvrir, tire le dossier du canapé vers toi.",
          "Si tu as un doute, écris-nous et on t'aide.",
          "Les draps et la couette du canapé-lit sont dans un paquet, dans l'armoire de la chambre principale."),
    box=dict(tit="Parking", sub="Box n° {box}", h1="Ton box privé",
             p1="Box n° {box} au niveau -2. Utilise uniquement ton box. La télécommande du parking est dans l'appartement.",
             cargador=" Tu y trouveras une borne de recharge pour voiture électrique.",
             ul=["Ne laisse pas la porte du garage ouverte.", "Ne te gare pas en dehors du box ni dans les parties communes.", "Gare la voiture entièrement à l'intérieur du box."],
             h2="Pour sortir", p2="Tu peux sortir sans la télécommande : appuie sur le bouton à gauche de la porte du parking (on le montre à la fin de la vidéo du check-in).",
             av="En partant, laisse la télécommande dans l'appartement", av2="En cas de perte, le remplacement coûte 150 €."),
    whirlpool=("Lave-linge séchant", "Comment le lancer",
               ["Appuie sur ON/OFF pour l'allumer.", "Tourne le sélecteur jusqu'au programme voulu.", "Appuie sur START/PAUSE pour démarrer."],
               "Programmes",
               ["<b>Laver et sécher</b> : Lavage & Séchage 90' ou 45'.", "<b>Lavage seul</b> : Mixte, Blanc, Coton, Eco 40-60, Délicat, Synthétiques, Laine, 20 ºC et Rapide 30'.",
                "<b>Autres</b> : Rinçage & Essorage, Essorage & Vidange, et Vapeur (Steam Refresh) pour rafraîchir le linge."],
               "Conseils", ["Pour bien sécher, ne dépasse pas 6 kg de linge.", "Au quotidien, l'Eco 40-60 lave bien et consomme peu."]),
    aeg=dict(lav=("Lave-linge", ["Mets le linge (8 kg maximum).", "Ajoute la lessive dans le bac ou une capsule dans le tambour.", "Ferme bien la porte.", "Tourne le sélecteur jusqu'au programme.", "Appuie sur Départ/Pause."],
                  "Quel programme choisir", ["Eco 40-60 : pour presque tout.", "Coton : linge courant.", "20 min – 3 kg : lavage rapide.", "Délicat : linge fragile."]),
             sec=("Sèche-linge", ["Mets le linge (8 kg maximum) et ferme bien la porte.", "Tourne le sélecteur jusqu'au programme.", "Si tu veux, choisis le niveau de séchage (repassage, armoire ou extra).", "Appuie sur Départ/Pause."],
                  "Conseils", ["Pour consommer moins, utilise Coton Eco.", "Pour moins de plis, active l'option Anti-froissage."])),
    moulinex=(["Branche-le et mets le pain dans les fentes.", "Choisis le niveau de cuisson, de 1 à 6.", "Abaisse le levier. Le pain remonte tout seul à la fin.", "Appuie sur Stop pour l'arrêter avant."],
              "Uniquement pour le pain, sans objet métallique. Débranche-le avant de le nettoyer."),
    vitamix=["Pose le bol sur le socle et verse d'abord les liquides. Vérifie que le couvercle est bien en place.",
             "Allume l'interrupteur sur le côté et tourne le bouton en commençant par une vitesse basse.",
             "Augmente la vitesse petit à petit. Tu peux ajouter des ingrédients par l'ouverture du couvercle.",
             "À la fin, baisse la vitesse et éteins-le. Pour le nettoyer, mixe 30 secondes de l'eau tiède avec une goutte de savon."],
 ),
 "pt": dict(
    termo=('O termóstato', 'Tens um termóstato em cada quarto. Deixamo-los bloqueados a cerca de 21 ºC. Se quiseres outra temperatura, escreve-nos e mudamos à distância.', 'Se for muito tarde e não te respondermos, podes mudá-la tu:', ['Mantém carregado o botão de informação uns segundos, até o cadeado desaparecer.', 'Com + e − escolhe a temperatura.', 'Volta a carregar no mesmo botão para a guardar.']),
    sofa=("Sofá-cama", "Como abrir",
          "Para o abrir, puxa o encosto do sofá na tua direção.",
          "Se tiveres dúvidas, escreve-nos e ajudamos.",
          "Os lençóis e o edredão do sofá-cama estão num pacote dentro do roupeiro do quarto principal."),
    box=dict(tit="Garagem", sub="Box n.º {box}", h1="A tua box privada",
             p1="Box n.º {box} no piso -2. Usa só a tua box. O comando da garagem está dentro do apartamento.",
             cargador=" Lá dentro tens um carregador para carro elétrico.",
             ul=["Não deixes a porta da garagem aberta.", "Não estaciones fora da box nem nas zonas comuns.", "Estaciona o carro completamente dentro da box."],
             h2="Para sair", p2="Podes sair sem o comando: carrega no botão do lado esquerdo da porta da garagem (mostramos no fim do vídeo do check-in).",
             av="Quando saíres, deixa o comando dentro do apartamento", av2="Se se perder, a substituição custa 150 €."),
    whirlpool=("Máquina de lavar e secar", "Como a pôr a trabalhar",
               ["Carrega em ON/OFF para a ligar.", "Roda o seletor até ao programa que queres.", "Carrega em START/PAUSE para começar."],
               "Programas",
               ["<b>Lavar e secar</b>: Lavar e Secar 90' ou 45'.", "<b>Só lavar</b>: Misto, Branco, Algodão, Eco 40-60, Delicado, Sintéticos, Lã, 20 ºC e Rápido 30'.",
                "<b>Outros</b>: Enxaguar e centrifugar, Centrifugar e esvaziar, e Vapor (Steam Refresh) para refrescar a roupa."],
               "Dicas", ["Para secar bem, não passes dos 6 kg de roupa.", "No dia a dia, o Eco 40-60 lava bem e gasta pouco."]),
    aeg=dict(lav=("Máquina de lavar", ["Põe a roupa (máximo 8 kg).", "Põe detergente na gaveta ou uma cápsula no tambor.", "Fecha bem a porta.", "Roda o seletor até ao programa.", "Carrega em Início/Pausa."],
                  "Que programa usar", ["Eco 40-60: para quase tudo.", "Algodão: roupa normal.", "20 min – 3 kg: lavagem rápida.", "Delicados: roupa delicada."]),
             sec=("Máquina de secar", ["Põe a roupa (máximo 8 kg) e fecha bem a porta.", "Roda o seletor até ao programa.", "Se quiseres, escolhe o nível de secagem (engomar, armário ou extra).", "Carrega em Início/Pausa."],
                  "Dicas", ["Para gastar menos, usa Algodão Eco.", "Para a roupa sair com menos vincos, ativa a opção Antirrugas."])),
    moulinex=(["Liga-a à corrente e põe o pão nas ranhuras.", "Escolhe o nível de tostagem, de 1 a 6.", "Baixa a alavanca. O pão salta sozinho no fim.", "Carrega em Stop se a quiseres parar antes."],
              "Só para pão, sem objetos de metal. Desliga-a da corrente antes de a limpar."),
    vitamix=["Põe o copo na base e junta primeiro os líquidos. Confirma que a tampa está bem encaixada.",
             "Liga o interruptor lateral e roda o botão começando na velocidade baixa.",
             "Aumenta a velocidade aos poucos. Podes juntar ingredientes pela abertura da tampa.",
             "No fim, baixa a velocidade e desliga. Para a limpar, bate 30 segundos com água morna e uma gota de detergente."],
 ),
}
