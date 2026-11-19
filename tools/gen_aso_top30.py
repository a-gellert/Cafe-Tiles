# -*- coding: utf-8 -*-
"""
Generates production-ready ASO metadata for top 30 languages / regions:
- Google Play Title (<= 30 chars)
- iOS App Store Subtitle (<= 30 chars)
- Google Play Short Description (<= 80 chars)
- iOS Keywords Field (<= 100 chars, comma-separated without spaces)
- Full Description with high-converting mid-tail search keywords
- Localized Screenshot Captions for all 6 ASO slides (Badge, Title, Subtitle)
"""

import os
import json

DATA = [
    {
        "code": "en-US",
        "lang": "English (United States)",
        "region": "US, Canada, Global",
        "title": "Cafe Tiles: Triple Match 3D",
        "subtitle": "Relaxing Tile Match Cafe Game",
        "short_desc": "Match 3 food tiles, serve cute animal guests & decorate your cozy dream cafe!",
        "keywords_ios": "tile,match,triple,mahjong,connect,cafe,decor,puzzle,offline,relax,cozy,zen,food,animals,board,brain",
        "primary_mid_keywords": ["triple tile match", "tile match cafe", "cozy mahjong puzzle", "food match 3", "cafe decor game", "relaxing offline puzzle"],
        "full_desc": """Welcome to Cafe Tiles – the cozy, relaxing triple tile matching puzzle game!

Step into your warm coffee shop where delicious treats meet satisfying tile-matching fun. Match tasty food tiles, clear challenging layers, serve adorable animal guests, and earn coins to renovate and decorate the cafe of your dreams!

🍰 WHY YOU'LL LOVE CAFE TILES:
• Satisfying Triple Match: Tap and match 3 identical dishes (croissants, burgers, donuts, pizza, coffee and sushi) to clear the board.
• Serve Cute Animal Guests: Deliver fresh orders to charming customers like Bear, Bunny, Cat, Panda, Fox and Penguin to collect big tips!
• Decorate & Renovate: Use your hard-earned coins to upgrade wallpaper, barista counters, dessert displays, lush plants, and cozy seating.
• Powerful Boosters: Stuck on a tricky board? Use Undo, Shuffle, and Rush Order to create big combos and clear golden tiles.
• Play at Your Own Pace: No stressful timers, no penalties, and 100% offline friendly. Enjoy calm zen puzzle moments anywhere, anytime.
• Cafe Guest Album: Build friendships with your visitors, level up their hearts, and unlock secret rewards!

If you love tile matching, mahjong connect, cozy cafe simulators, or zen puzzle games, Cafe Tiles is your perfect cup of coffee. Download now and start your cozy cafe adventure!""",
        "screens": [
            {"badge": "COZY TILE MATCHING", "title": "MATCH 3 TILES!", "sub": "Relaxing puzzle with delicious treats"},
            {"badge": "GUESTS & ORDERS", "title": "SERVE CAFE GUESTS!", "sub": "Complete orders and collect generous tips"},
            {"badge": "JUICY COMBOS", "title": "CREATE BIG COMBOS!", "sub": "Use powerful boosters & golden tiles"},
            {"badge": "INTERIOR DESIGN", "title": "DECORATE YOUR CAFE!", "sub": "Design the cozy coffee shop of your dreams"},
            {"badge": "WIN & COLLECT", "title": "EARN 3 STARS!", "sub": "Unlock chests, coins and big rewards"},
            {"badge": "FRIEND COLLECTION", "title": "GUEST ALBUM!", "sub": "Meet all cute animal visitors & desserts"}
        ]
    },
    {
        "code": "en-GB",
        "lang": "English (United Kingdom / Commonwealth)",
        "region": "UK, Australia, New Zealand, Ireland",
        "title": "Cafe Tiles: Match 3 Puzzle",
        "subtitle": "Cosy Mahjong & Cafe Renovation",
        "short_desc": "Match triple tiles, serve charming cafe guests & design your cosy coffee shop!",
        "keywords_ios": "tile,match,triple,mahjong,connect,cafe,coffee,decor,renovate,relax,cosy,puzzle,offline,food,brain",
        "primary_mid_keywords": ["triple tile puzzle", "cosy coffee shop game", "mahjong tile connect", "cafe renovation match 3", "relaxing offline games"],
        "full_desc": """Welcome to Cafe Tiles – the delightfully cosy triple tile matching puzzle!

Unwind in a peaceful cafe atmosphere where calming tile puzzles meet cafe design. Match 3 yummy food tiles, clear layered boards, serve delightful animal guests, and earn coins to renovate and decorate your charming coffee shop.

☕ KEY FEATURES:
• Classic Triple Match Fun: Connect 3 identical tiles to clear layers of pastries, drinks, and savoury treats.
• Friendly Animal Guests: Serve tea, coffee, burgers and cakes to your lovely animal regulars and receive generous tips!
• Cosy Cafe Renovation: Upgrade your counter, hanging plants, fairy lights, and seating to build the ultimate coffee sanctuary.
• Strategic Boosters: Clear crowded boards with Undo, Shuffle, and Rush Order.
• Pure Relaxation: Zero pressure, no rush timers, and offline play support.

Download Cafe Tiles today and experience the most relaxing tile puzzle on mobile!""",
        "screens": [
            {"badge": "COSY TILE MATCH", "title": "MATCH 3 TILES!", "sub": "Relaxing puzzle with tasty treats"},
            {"badge": "ORDERS & TIPS", "title": "SERVE CAFE GUESTS!", "sub": "Complete orders and collect tips"},
            {"badge": "EXCITING COMBOS", "title": "CREATE BIG COMBOS!", "sub": "Use boosters & reveal golden tiles"},
            {"badge": "CAFE MAKEOVER", "title": "DECORATE YOUR CAFE!", "sub": "Design your dream coffee shop"},
            {"badge": "STAR REWARDS", "title": "EARN 3 STARS!", "sub": "Open chests & collect bonus coins"},
            {"badge": "CHARMING FRIENDS", "title": "GUEST ALBUM!", "sub": "Befriend lovely animal visitors"}
        ]
    },
    {
        "code": "ru",
        "lang": "Russian (Русский)",
        "region": "Russia, CIS, Eastern Europe",
        "title": "Cafe Tiles: Три Плитки Маджонг",
        "subtitle": "Уютное кафе и три в ряд плитки",
        "short_desc": "Собирай тройки блюд, обслуживай милых гостей и украшай уютное кафе без таймеров!",
        "keywords_ios": "три,плитки,маджонг,пазл,головоломка,кафе,декор,кофейня,без интернета,релакс,животные,еда,оффлайн",
        "primary_mid_keywords": ["три плитки маджонг", "головоломка три плитки", "декор кофейни игра", "уютная игра без интернета", "три в ряд животные"],
        "full_desc": """Добро пожаловать в Cafe Tiles — уютную и расслабляющую головоломку «три плитки» в атмосфере тёплой кофейни!

Разбирай аппетитные слоистые столы, находи тройки одинаковых блюд (круассаны, пицца, кофе, пончики, бургеры и суши), радуй милых зверей быстрыми заказами и обустраивай кафе своей мечты!

☕ ОСОБЕННОСТИ ИГРЫ:
• Уютный геймплей 3 плитки: понятные правила маджонг-коннекта — собирай по 3 одинаковых блюда на поднос, чтобы очистить поле.
• Заказы милых гостей: Медвежонок, Кот, Зайка, Панда, Лис и Пингвин ждут свои любимые блюда и оставляют щедрые чаевые!
• Обустройство и дизайн: трать заработанные монеты на стильные обои, современную кофемашину, витрину с десертами, комнатные растения и столы.
• Мощные комбо и бустеры: используй «Отмену», «Перемешивание» и «Срочный заказ», чтобы проходить самые интересные уровни и открывать золотые плитки.
• Игра без стресса и таймеров: гости никогда не уходят обиженными, а игра работает без интернета (офлайн).
• Альбом посетителей: прокачивай дружбу с каждым гостем, заполняй сердечки и получай особые награды!

Любишь маджонг, три в ряд, головоломки с плитками и симуляторы кафе? Скачивай Cafe Tiles бесплатно прямо сейчас!""",
        "screens": [
            {"badge": "УЮТНЫЙ МАДЖОНГ", "title": "СОБИРАЙ ТРОЙКИ!", "sub": "Вкусный маджонг и любимые блюда"},
            {"badge": "ГОСТИ И ЗАКАЗЫ", "title": "ОБСЛУЖИВАЙ ГОСТЕЙ!", "sub": "Выполняй заказы и получай чаевые"},
            {"badge": "ЯРКИЕ ЭМОЦИИ", "title": "ДЕЛАЙ КОМБО!", "sub": "Используй бустеры и золотые блюда"},
            {"badge": "ДЕКОР И РЕМОНТ", "title": "УКРАШАЙ КАФЕ!", "sub": "Создай уютное заведение своей мечты"},
            {"badge": "ПОБЕДЫ И НАГРАДЫ", "title": "СОБИРАЙ НАГРАДЫ!", "sub": "3 звезды, сундуки и щедрые бонусы"},
            {"badge": "КОЛЛЕКЦИЯ ДРУЗЕЙ", "title": "АЛЬБОМ ГОСТЕЙ!", "sub": "Открой всех милых зверят и десерты"}
        ]
    },
    {
        "code": "es-419",
        "lang": "Spanish (Latin America / Español LatAm)",
        "region": "Mexico, Colombia, Argentina, Chile, Latin America",
        "title": "Cafe Tiles: Conectar Fichas",
        "subtitle": "Puzzle Triple y Decorar Café",
        "short_desc": "¡Une 3 fichas de comida, atiende clientes y decora la cafetería de tus sueños!",
        "keywords_ios": "fichas,conectar,triple,mahjong,rompecabezas,cafe,decorar,relajante,offline,sin internet,animales",
        "primary_mid_keywords": ["conectar fichas 3d", "triple ficha mahjong", "decorar cafeteria juego", "rompecabezas relajante sin internet", "juegos de comida tres en raya"],
        "full_desc": """¡Te damos la bienvenida a Cafe Tiles, el juego de emparejar 3 fichas más acogedor y relajante!

Entra en tu propia cafetería donde la deliciosa comida se une a la diversión de los rompecabezas. Junta 3 fichas idénticas de comida, supera capas de tableros, sirve pedidos a adorables animalitos y gana monedas para renovar tu negocio.

🍰 CARACTERÍSTICAS:
• Combina 3 fichas: Junta 3 postres, cafés, hamburguesas o pizzas iguales para limpiar la bandeja.
• Atiende a clientes adorables: Osito, Conejo, Zorro, Gato y Panda esperan sus delicias con generosas propinas.
• Decora tu cafetería: Personaliza paredes, barras de barista, vitrinas de pasteles, plantas y mesas.
• Potenciadores útiles: Supera niveles difíciles con Deshacer, Barajar y Pedido Rápido.
• Cero estrés y sin internet: Disfruta a tu propio ritmo, sin límites de tiempo molestos.

¡Descarga Cafe Tiles hoy y crea la cafetería más hermosa del mundo!""",
        "screens": [
            {"badge": "PUZZLE DE FICHAS", "title": "¡JUNTA 3 FICHAS!", "sub": "Relájate con comida deliciosa"},
            {"badge": "CLIENTES FELICES", "title": "¡SIRVE PEDIDOS!", "sub": "Atiende animales y gana propinas"},
            {"badge": "COMBOS INCREÍBLES", "title": "¡LOGRA COMBOS!", "sub": "Usa boosters y fichas doradas"},
            {"badge": "DISEÑO INTERIOR", "title": "¡DECORA TU CAFÉ!", "sub": "Crea la cafetería de tus sueños"},
            {"badge": "RECOMPENSAS", "title": "¡GANA 3 ESTRELLAS!", "sub": "Abre cofres con monedas y regalos"},
            {"badge": "COLECCIÓN", "title": "¡ÁLBUM DE AMIGOS!", "sub": "Descubre todos los clientes tiernos"}
        ]
    },
    {
        "code": "es-ES",
        "lang": "Spanish (Spain / Español)",
        "region": "Spain, Europe",
        "title": "Cafe Tiles: Triple Mahjong",
        "subtitle": "Puzle Relajante y Cafetería",
        "short_desc": "Empareja 3 fichas de comida, sirve a clientes adorables y reforma tu cafetería.",
        "keywords_ios": "fichas,mahjong,puzzle,triple,conectar,cafeteria,decorar,relax,sin wifi,offline,comida,mesa",
        "primary_mid_keywords": ["triple mahjong fichas", "puzle emparejar 3", "reformar cafeteria juego", "mahjong relajante sin wifi", "juegos de mesa casual"],
        "full_desc": """Descubre Cafe Tiles: el puzle de emparejar fichas tipo mahjong con gestión y decoración de cafetería.

Empareja 3 fichas de suculentos platos, despeja tableros en capas, atiende a simpáticos clientes animales y reúne monedas para reformar tu cafetería con el mejor estilo.

☕ PUNTOS DESTACADOS:
• Mecánica Triple Match: Empareja 3 fichas iguales para despejar la mesa y completar recetas.
• Simpáticos comensales: El oso, el gato, el zorro y el pingüino te premiarán con estupendas propinas.
• Reforma completa: Elige papel pintado, mostradores de madera, iluminación cálida y vitrinas de tartas.
• Potenciadores estratégicos: Utiliza Deshacer, Mezclar y Pedido Exprés en momentos clave.
• Totalmente relajante: Sin prisas ni cuentas atrás, con soporte offline para jugar donde quieras.

¡Instala Cafe Tiles y saborea la experiencia de puzle más reconfortante!""",
        "screens": [
            {"badge": "PUZLE RELAJANTE", "title": "¡EMPAREJA 3 FICHAS!", "sub": "Delicioso mahjong de comida"},
            {"badge": "PEDIDOS Y PROPINAS", "title": "¡SIRVE A TUS CLIENTES!", "sub": "Completa comandas con éxito"},
            {"badge": "GRANDES COMBOS", "title": "¡HAZ COMBOS!", "sub": "Activa potenciadores y fichas de oro"},
            {"badge": "REFORMA EL LOCAL", "title": "¡DECORA TU CAFÉ!", "sub": "Elige muebles y detalles únicos"},
            {"badge": "ESTRELLAS Y PREMIOS", "title": "¡LOGRA 3 ESTRELLAS!", "sub": "Abre cofres repletos de monedas"},
            {"badge": "ÁLBUM DE CLIENTES", "title": "¡ÁLBUM DE AMIGOS!", "sub": "Colecciona visitas y recuerdos"}
        ]
    },
    {
        "code": "pt-BR",
        "lang": "Portuguese (Brazil / Português Brasil)",
        "region": "Brazil",
        "title": "Cafe Tiles: Combinar 3 Peças",
        "subtitle": "Mahjong Relaxante e Decoração",
        "short_desc": "Combine 3 peças, sirva clientes fofos e decore sua cafeteria aconchegante!",
        "keywords_ios": "pecas,combinar,triplo,mahjong,quebra cabeca,cafe,decorar,relaxante,sem internet,offline,comida",
        "primary_mid_keywords": ["combinar 3 pecas", "triplo mahjong peças", "jogo de decorar cafeteria", "quebra cabeca offline comida", "jogos relaxantes sem wifi"],
        "full_desc": """Boas-vindas ao Cafe Tiles – o jogo de quebra-cabeça de combinar 3 peças mais aconchegante e relaxante!

Entre na sua própria cafeteria charmosa, onde deliciosos pratos se encontram com a diversão do mahjong. Combine 3 peças iguais de comida, sirva clientes fofos e ganhe moedas para reformar e decorar o café dos seus sonhos!

☕ POR QUE VOCÊ VAI AMAR:
• Combinação Tripla Satisfatória: Junte 3 peças de croissants, café, hambúrgueres, donuts e pizzas para limpar o tabuleiro.
• Clientes Animais Apaixonantes: Atenda o Urso, a Coelha, o Gato, o Panda e a Raposa para receber gorjetas generosas.
• Decore e Renove: Troque papéis de parede, balcões de café, luzes, mesinhas e vitrines de doces.
• Bônus e Poderes: Use Desfazer, Embaralhar e Pedido Rápido para superar desafios e desbloquear peças douradas.
• Sem Pressa e Sem Internet: Jogue no seu próprio ritmo, sem cronômetros chatos e 100% offline.

Baixe Cafe Tiles agora mesmo e divirta-se criando o café mais acolhedor de todos!""",
        "screens": [
            {"badge": "COMBINAR PEÇAS", "title": "JUNTE 3 PEÇAS!", "sub": "Quebra-cabeça relaxante e saboroso"},
            {"badge": "CLIENTES E PEDIDOS", "title": "ATENDA OS CLIENTES!", "sub": "Sirva delícias e ganhe gorjetas"},
            {"badge": "SUPER COMBOS", "title": "FAÇA COMBOS!", "sub": "Use boosters e peças douradas"},
            {"badge": "DESIGN DE INTERIORES", "title": "DECORE SEU CAFÉ!", "sub": "Crie o espaço dos seus sonhos"},
            {"badge": "RECOMPENSAS", "title": "CONQUISTE 3 ESTRELAS!", "sub": "Abra baús cheios de moedas"},
            {"badge": "COLEÇÃO FOFA", "title": "ÁLBUM DE AMIGOS!", "sub": "Conheça todos os animais clientes"}
        ]
    },
    {
        "code": "pt-PT",
        "lang": "Portuguese (Portugal / Português)",
        "region": "Portugal, Europe, Africa Lusophone",
        "title": "Cafe Tiles: Triplo Mahjong",
        "subtitle": "Puzzle de Peças e Café Zen",
        "short_desc": "Associa 3 peças deliciosas, atende animais giros e renova o teu café relaxante!",
        "keywords_ios": "pecas,puzzle,triplo,mahjong,cafe,renovar,decorar,relax,sem internet,animais,offline,tabuleiro",
        "primary_mid_keywords": ["triplo puzzle pecas", "mahjong de comida", "renovar cafe jogo", "jogos de tabuleiro relaxantes", "puzzle sem internet"],
        "full_desc": """Bem-vindo ao Cafe Tiles, o puzzle de associação tripla de peças ambientado numa acolhedora cafetaria!

Combina 3 peças de deliciosas iguarias, desvenda camadas desafiantes, serve clientes animais amorosos e angaria moedas para remodelar o espaço a teu gosto.

🍰 DESTAQUES:
• Mecânica Tripla Intuitiva: Agrupa 3 peças idênticas de bolos, café e salgados.
• Clientes Especiais: O Urso, a Raposa e o Gato esperam ansiosos pelos seus pedidos.
• Remodelação Completa: Escolhe papel de parede, balcões elegantes e mesinhas de esplanada.
• Sem Limites de Tempo: Um jogo zen feito para descontrair, com funcionamento offline.

Instala já o Cafe Tiles e desfruta de momentos de pura tranquilidade!""",
        "screens": [
            {"badge": "PUZZLE DE PEÇAS", "title": "ASSOCIA 3 PEÇAS!", "sub": "Descontração com doces e café"},
            {"badge": "ATENDIMENTO", "title": "SERVE OS CLIENTES!", "sub": "Prepara pedidos e ganha gorjetas"},
            {"badge": "GRANDES COMBOS", "title": "CRIA COMBOS!", "sub": "Aproveita ajudas e peças douradas"},
            {"badge": "REMODELAÇÃO", "title": "DECORA O TEU CAFÉ!", "sub": "Transforma o teu espaço de sonho"},
            {"badge": "PRÉMIOS", "title": "GANHA 3 ESTRELAS!", "sub": "Desbloqueia arcas e moedas"},
            {"badge": "COLEÇÃO", "title": "ÁLBUM DE AMIGOS!", "sub": "Reúne todas as visitas adoráveis"}
        ]
    },
    {
        "code": "de-DE",
        "lang": "German (Deutsch)",
        "region": "Germany, Austria, Switzerland",
        "title": "Cafe Tiles: 3 Kacheln Puzzle",
        "subtitle": "Mahjong & Café Dekorieren",
        "short_desc": "Finde 3 gleiche Kacheln, bediene süße Gäste und gestalte dein gemütliches Café!",
        "keywords_ios": "kacheln,puzzle,3 gewinnt,mahjong,verbinden,cafe,dekorieren,entspannung,offline,tiere,denkspiel",
        "primary_mid_keywords": ["kacheln 3 gewinnt", "mahjong kacheln verbinden", "cafe dekorieren spiel", "entspannendes denkspiel offline", "tiere bedienen puzzle"],
        "full_desc": """Willkommen bei Cafe Tiles – dem herrlich entspannenden Kachel-Kombinations-Puzzle im gemütlichen Kaffeehaus!

Kombiniere 3 gleiche Essens-Kacheln, räume vielschichtige Tische ab, bediene goldige Tiergäste und sammle Münzen, um dein Traum-Café liebevoll einzurichten.

☕ HIGHLIGHTS:
• Beliebtes 3-Kacheln-Prinzip: Verbinde 3 gleiche Kacheln (Croissants, Burger, Donuts, Pizza, Kaffee), um das Spielfeld zu leeren.
• Niedliche Tierkundschaft: Bär, Hase, Katze, Panda und Pinguin freuen sich auf ihre Bestellungen und belohnen dich mit Trinkgeld!
• Café Renovieren & Gestalten: Verschönere Wände, Espresso-Bars, Kuchentheken und gemütliche Sitzecken.
• Hilfreiche Booster: Meistere knifflige Runden mit Rückgängig, Mischen und Sofort-Bestellung.
• Völlig ohne Zeitdruck: Entspanne dich ohne tickende Uhren – überall offline spielbar.

Lade Cafe Tiles jetzt herunter und genieße deine gemütliche Denkspiel-Auszeit!""",
        "screens": [
            {"badge": "GEMÜTLICHES PUZZLE", "title": "FINDE 3 KACHELN!", "sub": "Entspannender Mahjong-Spaß"},
            {"badge": "GÄSTE & BESTELLUNGEN", "title": "BEDIENE DIE GÄSTE!", "sub": "Erfülle Wünsche für Trinkgeld"},
            {"badge": "STARKE COMBOS", "title": "STARTE COMBOS!", "sub": "Nutze Booster & Goldene Kacheln"},
            {"badge": "CAFÉ DESIGN", "title": "DEKORIERE DEIN CAFÉ!", "sub": "Richte dein Traum-Kaffeehaus ein"},
            {"badge": "BELOHNUNGEN", "title": "HOL DIR 3 STERNE!", "sub": "Öffne Truhen voll Münzen"},
            {"badge": "GÄSTEBUCH", "title": "TIER-ALBUM!", "sub": "Lerne alle süßen Besucher kennen"}
        ]
    },
    {
        "code": "fr-FR",
        "lang": "French (Français)",
        "region": "France, Canada, Belgium, Switzerland",
        "title": "Cafe Tiles: Triple Tuiles 3D",
        "subtitle": "Mahjong Zen & Déco de Café",
        "short_desc": "Associe 3 tuiles gourmandes, sers d'adorables clients et décore ton café cozy !",
        "keywords_ios": "tuiles,associer,triple,mahjong,casse tete,cafe,deco,zen,relax,sans wifi,animaux,hors ligne,repas",
        "primary_mid_keywords": ["triple tuiles puzzle", "mahjong connecter nourriture", "jeu decoration cafe restaurant", "casse tete zen sans wifi", "jeu animaux mignon hors ligne"],
        "full_desc": """Bienvenue dans Cafe Tiles – le jeu de réflexion et d'association de tuiles le plus chaleureux et apaisant !

Installe-toi dans ton charmant salon de thé : associe 3 tuiles identiques de mets succulents, sers d'adorables animaux et gagne des pièces pour rénover et décorer le café de tes rêves.

🍰 CE QUI T'ATTEND :
• Association par 3 stimulante : Relie 3 tuiles (croissants, burgers, sushis, donuts, café) pour vider le plateau.
• Clients animaux trop mignons : L'Ours, le Lapin, le Chat, le Renard et le Panda attendent leurs commandes avec de généreux pourboires !
• Rénovation & Décoration : Choisis le papier peint, le comptoir barista, les vitrines de pâtisseries et les plantes vertes.
• Boosters stratégiques : Débloque les situations serrées avec Annuler, Mélanger et Commande Express.
• 100% Détente : Aucun chronomètre stressant, pas de pénalités et jouable totalement hors ligne.

Télécharge Cafe Tiles dès maintenant et savoure un pur moment de relaxation !""",
        "screens": [
            {"badge": "CASSE-TÊTE ZEN", "title": "ASSOCIE 3 TUILES !", "sub": "Détente assurée et gourmandises"},
            {"badge": "SERVICE CLIENT", "title": "SERS LES CLIENTS !", "sub": "Honore les commandes et pourboires"},
            {"badge": "SUPER COMBOS", "title": "CRÉE DES COMBOS !", "sub": "Active les boosters et tuiles d'or"},
            {"badge": "DÉCORATION DU CAFÉ", "title": "DÉCORE TON CAFÉ !", "sub": "Aménage le salon de thé idéal"},
            {"badge": "RÉCOMPENSES", "title": "GAGNE 3 ÉTOILES !", "sub": "Ouvre des coffres remplis de pièces"},
            {"badge": "ALBUM D'AMIS", "title": "ALBUM DES INVITÉS !", "sub": "Découvre tous les animaux fidèles"}
        ]
    },
    {
        "code": "it-IT",
        "lang": "Italian (Italiano)",
        "region": "Italy, Switzerland",
        "title": "Cafe Tiles: Tris di Tessere",
        "subtitle": "Mahjong Relax & Arreda il Bar",
        "short_desc": "Abbina 3 tessere gustose, servi clienti carini e arreda il tuo bar accogliente!",
        "keywords_ios": "tessere,abbinare,tris,mahjong,rompicapo,caffe,bar,arredare,relax,senza internet,animali,cibo",
        "primary_mid_keywords": ["tris tessere mahjong", "abbina 3 tessere", "arredare bar gioco", "rompicapo rilassante offline", "giochi da tavolo cibo"],
        "full_desc": """Benvenuto su Cafe Tiles – il rilassante gioco rompicapo di abbinamento a 3 tessere nel tuo caffè preferito!

Entra nella tua accogliente caffetteria: abbina 3 tessere con deliziosi cibi, servi simpatici animali e guadagna monete per ristrutturare e arredare il locale dei tuoi desideri.

☕ CARATTERISTICHE PRINCIPALI:
• Divertente Tris di Tessere: Abbina 3 tessere uguali (croissant, caffè espresso, hamburger, pizza) per liberare il vassoio.
• Clienti Animali Tenerissimi: Servi l'Orsetto, il Gatto, il Coniglio e il Panda per ricevere ricche mance!
• Arreda e Personalizza: Scegli carta da parati, banconi barista, vetrine dei dolci, piante e tavolini eleganti.
• Booster Utili: Supera ogni ostacolo con Annulla, Rimescola e Ordine Rapido.
• Senza Ansia né Timer: Gioca con la massima calma, perfetto anche senza connessione internet.

Scarica subito Cafe Tiles e crea la caffetteria più accogliente del mondo!""",
        "screens": [
            {"badge": "ROMPICAPO RELAX", "title": "ABBINA 3 TESSERE!", "sub": "Divertimento mahjong con cibi golosi"},
            {"badge": "ORDINI E MANCE", "title": "SERVI I CLIENTI!", "sub": "Prepara le ordinazioni con cura"},
            {"badge": "COMBO FANTASTICHE", "title": "CREA GRANDI COMBO!", "sub": "Usa i booster e le tessere dorate"},
            {"badge": "DESIGN DEL BAR", "title": "ARREDA IL TUO BAR!", "sub": "Rinnova il locale dei tuoi sogni"},
            {"badge": "RICCHI PREMI", "title": "CONQUISTA 3 STELLE!", "sub": "Apri forzieri pieni di monete"},
            {"badge": "ALBUM DEGLI OSPITI", "title": "ALBUM DEGLI OSPITI!", "sub": "Colleziona tutti i teneri visitatori"}
        ]
    },
    {
        "code": "tr-TR",
        "lang": "Turkish (Türkçe)",
        "region": "Turkey, MENA",
        "title": "Cafe Tiles: 3'lü Taş Eşleme",
        "subtitle": "Mahjong Bulmaca & Kafe Tasarım",
        "short_desc": "3 lezzetli taşı eşle, sevimli müşterilere servis yap ve rüya kafeni tasarla!",
        "keywords_ios": "tas,esleme,mahjong,bulmaca,kafe,tasarim,dekor,rahatlatici,internetsiz,hayvanlar,zeka,3 eslestir",
        "primary_mid_keywords": ["3lu tas esleme bulmaca", "mahjong tas baglama", "kafe dekorasyon oyunu", "internetsiz zeka oyunlari", "rahatlatici eslestirme"],
        "full_desc": """Cafe Tiles'a hoş geldiniz – sıcak kahve kokuları arasında huzur veren 3'lü taş eşleme bulmaca oyunu!

Kendi şirin kafenizin başına geçin: Lezzetli yiyecek taşlarını üçerli eşleştirin, sevimli hayvan müşterilerin siparişlerini hazırlayın ve kazandığınız altınlarla kafenizi baştan aşağı dekore edin!

☕ OYUN ÖZELLİKLERİ:
• Bağımlılık Yapan 3'lü Eşleme: Kruvasan, kahve, burger, donut ve pizzaları üçerli eşleştirip masayı temizleyin.
• Tatlı Hayvan Müşteriler: Ayıcık, Tavşan, Kedi, Panda ve Tilki'ye siparişlerini yetiştirip cömert bahşişler toplayın!
• Kafe Yenileme & Dekor: Duvar kağıtları, şık tezgahlar, tatlı vitrinleri ve çiçeklerle kafenizi güzelleştirin.
• Güçlü Destekler: Geri Al, Karıştır ve Hızlı Sipariş jokerleriyle zorlu tahtaları kolayca çözün.
• Zamansız ve Rahatlatıcı: Süre kısıtlaması yok, internet gerektirmez (çevrimdışı oynanabilir).

Hemen Cafe Tiles'ı indirin ve en keyifli bulmaca macerasına başlayın!""",
        "screens": [
            {"badge": "HUZURLU BULMACA", "title": "3 TAŞI EŞLEŞTİR!", "sub": "Leziz yiyeceklerle mahjong keyfi"},
            {"badge": "MÜŞTERİ SERVİSİ", "title": "MÜŞTERİLERİ DOYUR!", "sub": "Siparişleri tamamla, bahşiş kazan"},
            {"badge": "GÜÇLÜ KOMBOLAR", "title": "KOMBOLAR YAP!", "sub": "Jokerleri ve altın taşları kullan"},
            {"badge": "KAFE TASARIMI", "title": "KAFENİ YENİLE!", "sub": "Hayalindeki sıcak mekanı oluştur"},
            {"badge": "YILDIZ ÖDÜLLERİ", "title": "3 YILDIZ KAZAN!", "sub": "Sandıkları aç ve altınları topla"},
            {"badge": "SEVİMLİ DOSTLAR", "title": "MİSAFİR ALBÜMÜ!", "sub": "Tüm sevimli ziyaretçileri keşfet"}
        ]
    },
    {
        "code": "ja-JP",
        "lang": "Japanese (日本語)",
        "region": "Japan",
        "title": "カフェタイルズ: 3マッチ タイルパズル",
        "subtitle": "麻雀ソリティア & カフェ模様替え",
        "short_desc": "同じ料理タイルを3つ揃えて可愛い動物客をおもてなし！癒しのカフェ作りパズル。",
        "keywords_ios": "タイル,3マッチ,パズル,麻雀,ソリティア,カフェ,模様替え,癒し,動物,オフライン,脳トレ,無料,暇つぶし",
        "primary_mid_keywords": ["タイルマッチ 3マッチ", "麻雀ソリティア カフェ", "癒し パズルゲーム 無料", "カフェ 模様替え ゲーム", "オフライン パズル 脳トレ"],
        "full_desc": """ほっと一息つける癒しのカフェへようこそ！『カフェタイルズ (Cafe Tiles)』は、のんびり遊べる3マッチ・タイルパズルゲームです。

おいしそうな料理のタイルを3つ揃えて消し、可愛い動物のお客さんたちに料理を提供しましょう！チップを集めれば、カフェの内装や家具を自由にリフォームできます。

☕ ゲームの魅力：
• 爽快な3マッチパズル：クロワッサン、コーヒー、バーガー、ドーナツなど同じタイルを3枚タップしてトレイから消去！
• 癒しの動物たち：クマ、ウサギ、ネコ、キツネ、パンダが来店。注文を届けてコインやチップをゲット！
• カフェのデコレーション：壁紙、カウンター、ケーキショーケース、観葉植物をアップグレードして理想のお店作り。
• 便利なアイテム：手詰まりになっても「一手戻す」「シャッフル」「お急ぎ注文」で楽しく解決。
• 時間制限なし・オフライン対応：焦る必要は一切なし！移動中や通信制限時でも安心して遊べます。

今すぐ『カフェタイルズ』をダウンロードして、自分だけの特別なカフェタイムをお楽しみください！""",
        "screens": [
            {"badge": "癒しのタイルパズル", "title": "3枚揃えて消そう！", "sub": "おいしい料理の麻雀パズル"},
            {"badge": "どうぶつのおもてなし", "title": "お客さんに料理を提供！", "sub": "注文を届けてチップをゲット"},
            {"badge": "爽快コンボ", "title": "コンボを繋げよう！", "sub": "ブースターと金タイルを活用"},
            {"badge": "インテリア模様替え", "title": "カフェを素敵にデコ！", "sub": "自分だけの夢のカフェ作り"},
            {"badge": "豪華な星とご褒美", "title": "3つ星クリア！", "sub": "宝箱を開けてコイン大量獲得"},
            {"badge": "なかよしコレクション", "title": "カフェアルバム！", "sub": "可愛い常連さんたちと仲良くなろう"}
        ]
    },
    {
        "code": "ko-KR",
        "lang": "Korean (한국어)",
        "region": "South Korea",
        "title": "카페 타일즈: 트리플 타일 매치 3",
        "subtitle": "힐링 마작 퍼즐 & 카페 꾸미기",
        "short_desc": "맛있는 타일을 3개 모아 귀여운 동물 손님을 맞이하고 나만의 아늑한 카페를 꾸며보세요!",
        "keywords_ios": "타일,3매치,퍼즐,마작,카페,꾸미기,힐링,동물,오프라인,두뇌,무료,트리플,음식,캐주얼",
        "primary_mid_keywords": ["트리플 타일 매치", "힐링 마작 퍼즐", "카페 꾸미기 게임", "오프라인 두뇌 퍼즐 무료", "음식 3매치 게임"],
        "full_desc": """따뜻하고 아늑한 분위기 속에서 즐기는 최고의 힐링 퍼즐 게임, Cafe Tiles에 오신 것을 환영합니다!

쟁반 위에 같은 음식 타일 3개를 모아 맞추고, 귀여운 동물 손님들의 주문을 완성하세요. 획득한 코인으로 나만의 감성 카페를 예쁘게 꾸밀 수 있습니다.

☕ 주요 특징:
• 재미있는 3매치 타일 퍼즐: 커피, 크루아상, 햄버거, 피자, 도넛 등 먹음직스러운 타일을 맞춰보세요.
• 사랑스러운 동물 손님: 곰, 토끼, 고양이, 팬더, 펭귄에게 맛있는 요리를 서빙하고 푸짐한 팁을 받으세요!
• 카페 인테리어 꾸미기: 벽지, 에스프레소 머신, 디저트 쇼케이스, 화분 등을 원하는 스타일로 업그레이드!
• 유용한 부스터: 되돌리기, 셔플, 즉시 주문 부스터로 막힘없이 통쾌한 콤보를 달성하세요.
• 타이머 없는 편안함: 시간제한 스트레스 제로! 인터넷 연결 없이 오프라인에서도 언제든 플레이 가능합니다.

지금 Cafe Tiles를 다운로드하고 달콤하고 평화로운 퍼즐 여행을 시작해보세요!""",
        "screens": [
            {"badge": "힐링 타일 퍼즐", "title": "3개 모아 매치하기!", "sub": "맛있는 음식 마작 퍼즐"},
            {"badge": "손님 주문 서빙", "title": "동물 손님을 맞이해요!", "sub": "주문을 완료하고 팁 획득"},
            {"badge": "짜릿한 콤보", "title": "연속 콤보 폭발!", "sub": "부스터와 황금 타일 활용하기"},
            {"badge": "카페 인테리어", "title": "나만의 카페 꾸미기!", "sub": "감성 넘치는 가구와 인테리어"},
            {"badge": "별점과 보상", "title": "별 3개 완벽 클리어!", "sub": "보물상자를 열고 코인 획득"},
            {"badge": "단골손님 앨범", "title": "동물 친구들 앨범!", "sub": "귀여운 손님들을 모아보세요"}
        ]
    },
    {
        "code": "zh-CN",
        "lang": "Chinese Simplified (简体中文)",
        "region": "China, Global Chinese",
        "title": "咖啡消消乐: 三重瓷砖连连看",
        "subtitle": "治愈系麻将消除与餐厅装修",
        "short_desc": "三消美食瓷砖，招待可爱动物顾客，翻新并装扮属于你的温馨梦幻咖啡馆！",
        "keywords_ios": "消消乐,瓷砖,三消,连连看,麻将,咖啡馆,装修,治愈,休闲,单机,免流量,益智,萌宠",
        "primary_mid_keywords": ["三重瓷砖消消乐", "治愈系连连看消除", "咖啡馆装修小游戏", "单机无需联网益智", "可爱动物经营三消"],
        "full_desc": """欢迎来到《咖啡消消乐》(Cafe Tiles) —— 一款治愈心灵、轻松惬意的三重瓷砖消除与咖啡馆装扮手游！

轻点三块相同的美味食物瓷砖即可消除。招待前来光顾的可爱小动物顾客，赚取丰厚小费，亲自翻新并设计充满咖啡香气的梦幻小店！

☕ 游戏特色：
• 经典三重瓷砖消除：将3块牛角包、咖啡、甜甜圈、汉堡或披萨放入托盘即可消除，规则简单超解压！
• 治愈系萌宠顾客：小熊、兔兔、猫咪、小狐狸、熊猫等你喂饱，为你送上满满好评与小费金币。
• 自由装修梦幻咖啡厅：更换复古墙纸、升级意式咖啡机、摆放甜品冷柜、点缀绿植与温馨餐桌。
• 强力道具助阵：撤回、洗牌、加急订单道具助你轻松应对高难度关卡，爽快连击！
• 无限时、零压力：没有烦人的倒计时惩罚，离线单机无网络随时随地想玩就玩。

立即下载《咖啡消消乐》，开启温暖惬意的消除时光！""",
        "screens": [
            {"badge": "治愈瓷砖消除", "title": "收集三张消除！", "sub": "美食连连看轻松解压"},
            {"badge": "萌宠点餐上菜", "title": "招待动物顾客！", "sub": "完成点单赚取丰厚小费"},
            {"badge": "爽快连击", "title": "触发超神连击！", "sub": "巧用神奇道具与黄金瓷砖"},
            {"badge": "咖啡馆装扮", "title": "随心装扮咖啡厅！", "sub": "打造你心中的治愈小天地"},
            {"badge": "通关星级奖励", "title": "勇夺三星好评！", "sub": "开启神秘宝箱金币满满"},
            {"badge": "顾客纪念册", "title": "好友图鉴纪念册！", "sub": "解锁所有常客与招牌甜品"}
        ]
    },
    {
        "code": "zh-TW",
        "lang": "Chinese Traditional (繁體中文)",
        "region": "Taiwan, Hong Kong, Global Traditional",
        "title": "咖啡瓷磚: 三重消消樂 3D",
        "subtitle": "療癒麻將配對與咖啡館裝潢",
        "short_desc": "配對3個美味瓷磚，為可愛動物顧客上菜，親手打造並裝潢溫馨的夢想咖啡館！",
        "keywords_ios": "瓷磚,消消樂,配對,麻將,咖啡廳,裝潢,療癒,單機,休閒,益智,可愛,美食,免聯網",
        "primary_mid_keywords": ["三重瓷磚配對", "麻將連連看消消樂", "咖啡廳裝潢佈置", "療癒單機益智手遊", "可愛動物美食休閒"],
        "full_desc": """歡迎來到《咖啡瓷磚》(Cafe Tiles) —— 最溫暖療癒的三重瓷磚配對消消樂！

將3塊相同的美食瓷磚配對消除，為前來造訪的可愛動物顧客端上美味餐點，賺取金幣與小費，親手打造並裝潢屬於你的夢想咖啡廳！

☕ 遊戲特點：
• 經典暢快三重配對：找出3個可頌、香醇咖啡、漢堡或甜甜圈，輕鬆消除清空托盤。
• 討喜動物常客：熊熊、小兔、貓咪、狐狸與企鵝點餐，給予豐富回饋！
• 自由裝潢佈置：翻新質感吧台、更換特色壁紙、擺設精緻蛋糕櫃與綠意植栽。
• 實用輔助道具：步數復原、重新洗牌、急單速遞，助你連環消除拿高分。
• 隨心暢玩無壓力：無時間限制，離線單機免聯網隨時隨地享受放鬆時光。

立刻下載《咖啡瓷磚》，享受指尖上的香濃咖啡時光！""",
        "screens": [
            {"badge": "療癒瓷磚配對", "title": "配對3個瓷磚！", "sub": "美味料理消消樂輕鬆玩"},
            {"badge": "點餐與上菜", "title": "服務動物顧客！", "sub": "備齊餐點領取大筆小費"},
            {"badge": "連環COMBO", "title": "暢快觸發連擊！", "sub": "善用強力道具與黃金瓷磚"},
            {"badge": "夢想咖啡館", "title": "裝潢專屬咖啡廳！", "sub": "親手打造溫馨舒適角落"},
            {"badge": "通關獎勵", "title": "摘下3顆星星！", "sub": "解鎖寶箱收穫滿滿金幣"},
            {"badge": "回憶圖鑑", "title": "顧客好友相簿！", "sub": "收藏所有可愛動物足跡"}
        ]
    },
    {
        "code": "id-ID",
        "lang": "Indonesian (Bahasa Indonesia)",
        "region": "Indonesia, Southeast Asia",
        "title": "Cafe Tiles: Cocokkan 3 Balok",
        "subtitle": "Teka-teki Mahjong & Dekor Kafe",
        "short_desc": "Cocokkan 3 balok makanan, layani hewan lucu & hias kafe impianmu yang nyaman!",
        "keywords_ios": "balok,cocokkan,triple,mahjong,teka teki,kafe,dekor,santai,offline,tanpa internet,hewan,makanan",
        "primary_mid_keywords": ["cocokkan 3 balok", "game mahjong santai", "dekorasi kafe idaman", "puzzle offline tanpa kuota", "teka teki susun balok"],
        "full_desc": """Selamat datang di Cafe Tiles – game teka-teki mencocokkan 3 balok paling santai dan menyenangkan!

Masuki kedai kopi yang hangat: cocokkan 3 balok makanan lezat, layani pesanan para tamu hewan yang menggemaskan, dan kumpulkan koin untuk mendesain kafe impianmu.

☕ FITUR UNGGULAN:
• Teka-teki 3 Balok Seru: Ketuk dan cocokkan 3 balok croissant, kopi, burger, donat, dan piza.
• Pelanggan Hewan Lucu: Beruang, Kelinci, Kucing, dan Panda siap memberi tip koin melimpah!
• Hias & Renovasi Kafe: Ganti wallpaper, meja kasir, etalase kue, dan kursi estetik.
• Booster Pembantu: Gunakan Batal, Acak, dan Pesanan Kilat untuk kombo spektakuler.
• Tanpa Timer & Offline: Mainkan dengan santai tanpa kuota internet di mana saja.

Unduh Cafe Tiles sekarang dan mulailah petualangan mengelola kafe santaimu!""",
        "screens": [
            {"badge": "PUZZLE SANTAI", "title": "COCOKKAN 3 BALOK!", "sub": "Mahjong makanan lezat & seru"},
            {"badge": "LAYANI PESANAN", "title": "LAYANI PELANGGAN!", "sub": "Selesaikan pesanan & raih tip"},
            {"badge": "KOMBO DAHSYAT", "title": "CIPTAKAN KOMBO!", "sub": "Pakai booster & balok emas"},
            {"badge": "DEKORASI KAFE", "title": "HIAS KAFE IMPIAN!", "sub": "Rancang interior kedai kopi"},
            {"badge": "BINTANG & HADIAH", "title": "RAIH 3 BINTANG!", "sub": "Buka peti penuh koin emas"},
            {"badge": "ALBUM SAHABAT", "title": "ALBUM PELANGGAN!", "sub": "Temui semua hewan langganan"}
        ]
    },
    {
        "code": "vi-VN",
        "lang": "Vietnamese (Tiếng Việt)",
        "region": "Vietnam",
        "title": "Cafe Tiles: Nối 3 Ô Trúc",
        "subtitle": "Xếp Ô Thư Giãn & Trang Trí",
        "short_desc": "Nối 3 ô món ăn, phục vụ khách thú và trang trí quán cà phê ấm cúng của bạn!",
        "keywords_ios": "noi o,xep hinh,triple,mahjong,giai do,quan cafe,trang tri,thu gian,ngoai tuyen,dong vat,do an",
        "primary_mid_keywords": ["noi 3 o giong nhau", "xep hinh mahjong thu gian", "trang tri quan ca phe", "game giai do khong can mang", "tro choi noi o de thuong"],
        "full_desc": """Chào mừng bạn đến với Cafe Tiles – tựa game giải đố nối 3 ô thức ăn ấm cúng và thư giãn tuyệt đối!

Bước vào tiệm cà phê ngát hương thơm: nối 3 ô thức ăn giống nhau, phục vụ những vị khách thú cưng đáng yêu và kiếm tiền vàng để thiết kế quán cà phê mơ ước của bạn.

☕ ĐIỂM NỔI BẬT:
• Lối chơi ghép 3 gây nghiện: Ghép 3 ô bánh mì, cà phê, burger, bánh ngọt để dọn sạch khay.
• Khách hàng thú cưng siêu dễ thương: Phục vụ Gấu, Thỏ, Mèo, Cáo và Gấu Trúc để nhận tiền boa hậu hĩnh!
• Trang trí & Nâng cấp: Tự do chọn giấy dán tường, máy pha cà phê, tủ bánh kem và bàn ghế êm ái.
• Trợ thủ đắc lực: Sử dụng Hoàn tác, Trộn ô và Giao hỏa tốc khi gặp thế cờ khó.
• Thư giãn không áp lực: Không giới hạn thời gian, hỗ trợ chơi ngoại tuyến (offline) mọi lúc mọi nơi.

Tải ngay Cafe Tiles và tận hưởng những phút giây giải trí ngọt ngào!""",
        "screens": [
            {"badge": "GIẢI ĐỐ THƯ GIÃN", "title": "NỐI 3 Ô GIỐNG NHAU!", "sub": "Thử thách mahjong đồ ăn hấp dẫn"},
            {"badge": "PHỤC VỤ KHÁCH", "title": "CHIỀU LÒNG THƯỢNG ĐẾ!", "sub": "Giao món nhanh nhận tiền boa lớn"},
            {"badge": "COMBO BÙNG NỔ", "title": "TẠO COMBO ĐỈNH!", "sub": "Tận dụng ô vàng và trợ thủ"},
            {"badge": "TRANG TRÍ QUÁN", "title": "THIẾT KẾ QUÁN CAFE!", "sub": "Xây dựng tiệm cà phê trong mơ"},
            {"badge": "QUÀ TẶNG 3 SAO", "title": "ĐẠT 3 SAO XUẤT SẮC!", "sub": "Mở rương chứa đầy vàng"},
            {"badge": "SỔ TAY BẠN BÈ", "title": "ALBUM KHÁCH HÀNG!", "sub": "Gặp gỡ tất cả khách thú quen"}
        ]
    },
    {
        "code": "th-TH",
        "lang": "Thai (ไทย)",
        "region": "Thailand",
        "title": "Cafe Tiles: เกมจับคู่ 3 ไพ่",
        "subtitle": "เกมพัซเซิลและตกแต่งคาเฟ่",
        "short_desc": "จับคู่ไพ่อาหาร 3 ชิ้น เสิร์ฟแขกสัตว์สุดน่ารัก และตกแต่งคาเฟ่ในฝันของคุณ!",
        "keywords_ios": "จับคู่,ไพ่,พัซเซิล,คาเฟ่,ตกแต่ง,ผ่อนคลาย,ออฟไลน์,สัตว์,เกมฟรี,สมอง,อาหาร,เรียง 3",
        "primary_mid_keywords": ["เกมจับคู่ 3 ไพ่", "พัซเซิลไพ่นกกระจอก ผ่อนคลาย", "เกมแต่งร้านกาแฟ คาเฟ่", "เกมเล่นคนเดียว ออฟไลน์", "จับคู่ภาพอาหารสัตว์น่ารัก"],
        "full_desc": """ยินดีต้อนรับสู่ Cafe Tiles – เกมพัซเซิลจับคู่ไพ่อาหาร 3 ชิ้นแสนผ่อนคลายในบรรยากาศคาเฟ่แสนอบอุ่น!

จับคู่ไพ่เมนูอาหาร 3 ใบที่เหมือนกัน เสิร์ฟตามคำสั่งซื้อของเหล่าสัตว์น่ารัก และสะสมเหรียญทองเพื่อรีโนเวทร้านกาแฟในฝันของคุณ!

☕ จุดเด่นของเกม:
• จับคู่ 3 ไพ่สุดเพลิน: แตะไพ่ครัวซองต์ กาแฟ เบอร์เกอร์ พิซซ่า และโดนัท 3 ชิ้นเพื่อเคลียร์ถาด
• ลูกค้าสัตว์สุดคิ้วท์: เสิร์ฟหมี กระต่าย แมว จิ้งจอก แพนด้า และรับทิปเหรียญทองก้อนโต!
• ตกแต่งคาเฟ่ในสไตล์คุณ: เลือกวอลเปเปอร์ เคาน์เตอร์บาริสต้า ตู้โชว์เค้ก และโต๊ะเก้าอี้สุดน่านั่ง
• ตัวช่วยอัจฉริยะ: ปลดล็อกด่านยากด้วยฟังก์ชันเลิกทำ สลับไพ่ และเสิร์ฟด่วน
• ไร้กังวล ไร้เวลาจับ: เล่นสบายๆ ไม่มีตัวจับเวลากวนใจ รองรับการเล่นแบบออฟไลน์ 100%

ดาวน์โหลด Cafe Tiles เลยตอนนี้ แล้วมาสร้างคาเฟ่สุดน่ารักไปด้วยกัน!""",
        "screens": [
            {"badge": "พัซเซิลผ่อนคลาย", "title": "จับคู่ไพ่ 3 ชิ้น!", "sub": "เกมไพ่นกกระจอกอาหารแสนอร่อย"},
            {"badge": "เสิร์ฟความสุข", "title": "เสิร์ฟอาหารลูกค้าสัตว์!", "sub": "ทำตามออเดอร์และรับทิปงาม"},
            {"badge": "คอมโบต่อเนื่อง", "title": "ทำคอมโบสุดปัง!", "sub": "ใช้บูสเตอร์และไพ่ทองคำ"},
            {"badge": "ตกแต่งร้าน", "title": "แต่งคาเฟ่ในฝัน!", "sub": "ออกแบบร้านกาแฟสุดอบอุ่น"},
            {"badge": "รางวัลใหญ่", "title": "คว้า 3 ดาวเต็ม!", "sub": "เปิดหีบสมบัติรับเหรียญมากมาย"},
            {"badge": "อัลบั้มเพื่อนซี้", "title": "สมุดสะสมลูกค้า!", "sub": "พบกับแขกสัตว์ประจำร้าน"}
        ]
    },
    {
        "code": "pl-PL",
        "lang": "Polish (Polski)",
        "region": "Poland, Central Europe",
        "title": "Cafe Tiles: Dopasuj 3 Płytki",
        "subtitle": "Relaks Mahjong & Wystrój Kawy",
        "short_desc": "Dopasuj 3 płytki z jedzeniem, obsługuj gości i udekoruj przytulną kawiarnię!",
        "keywords_ios": "plytki,dopasuj,mahjong,puzzle,lamiglowka,kawiarnia,dekoracja,relaks,bez internetu,zwierzeta",
        "primary_mid_keywords": ["dopasuj 3 plytki", "mahjong laczenie plytek", "dekorowanie kawiarni gra", "relaksujaca lamiglowka offline", "gry logiczne bez wifi"],
        "full_desc": """Witaj w Cafe Tiles – niezwykle relaksującej grze logicznej polegającej na dopasowywaniu 3 płytek w przytulnej kawiarni!

Dopasuj 3 identyczne płytki z pysznym jedzeniem, czyść wielowarstwowe stoły, obsługuj uroczych zwierzęcych gości i zbieraj monety, aby urządzić kawiarnię swoich marzeń!

☕ NAJWAŻNIEJSZE CECHY:
• Satysfakcjonujące Dopasuj 3: Łącz po 3 rogaliki, kawy, burgery, pączki i pizzę.
• Uroczy Goście Kawiarni: Niedźwiedź, Królik, Kot i Panda nagrodzą Cię hojnymi napiwkami!
• Dekoracja i Aranżacja: Wybieraj tapety, lady baristy, gabloty z ciastami i rośliny.
• Sprytne Dopalacze: Cofaj ruchy, tasuj płytki i realizuj ekspresowe zamówienia.
• Pełen Relaks: Bez pośpiechu i bez limitu czasu, w 100% offline.

Pobierz Cafe Tiles już dziś i zrelaksuj się przy filiżance pysznej kawy!""",
        "screens": [
            {"badge": "RELAKS Z PUZZLAMI", "title": "DOPASUJ 3 PŁYTKI!", "sub": "Pyszny mahjong z przysmakami"},
            {"badge": "GOŚCIE I ZAMÓWIENIA", "title": "OBSŁUGUJ GOŚCI!", "sub": "Realizuj zamówienia po napiwki"},
            {"badge": "WIELKIE KOMBO", "title": "TWORZYJ KOMBO!", "sub": "Używaj dopalaczy i złotych płytek"},
            {"badge": "WYSTRÓJ WNĘTRZA", "title": "UDEKORUJ KAWIARNIĘ!", "sub": "Zaprojektuj kawiarnię marzeń"},
            {"badge": "ZDOBĄDŹ NAGRODY", "title": "ZDOBĄDŹ 3 GWIAZDKI!", "sub": "Otwieraj skrzynie pełne monet"},
            {"badge": "ALBUM PRZYJACIÓŁ", "title": "ALBUM GOŚCI!", "sub": "Poznaj wszystkich miłych bywalców"}
        ]
    },
    {
        "code": "nl-NL",
        "lang": "Dutch (Nederlands)",
        "region": "Netherlands, Belgium",
        "title": "Cafe Tiles: 3 Tegels Matchen",
        "subtitle": "Zen Mahjong & Café Inrichten",
        "short_desc": "Match 3 heerlijke tegels, bedien schattige dieren en richt je gezellige café in!",
        "keywords_ios": "tegels,matchen,triple,mahjong,puzzel,cafe,inrichten,decoreren,ontspannend,offline,dieren,eten",
        "primary_mid_keywords": ["3 tegels matchen", "mahjong verbinden puzzel", "cafe inrichten spel", "ontspannend denkspel offline", "leuke dieren bedienen"],
        "full_desc": """Welkom bij Cafe Tiles – het gezellige en ontspannende 3-tegels matchpuzzelspel!

Match 3 identieke tegels met heerlijk eten, bedien lieve dierenvrienden en verdien munten om je eigen knusse koffiebar in te richten.

☕ WAAROM JE HET GEWELDIG ZULT VINDEN:
• Heerlijk Tegels Matchen: Tik op 3 croissants, koffietjes, burgers en donuts om het bord leeg te spelen.
• Schattige Gasten: Beer, Haas, Kat en Panda belonen je met gulle fooien!
• Inrichten & Stylen: Upgrade je baristatoog, behang, planten en zitjes naar jouw smaak.
• Handige Boosters: Maak gebruik van Ongedaan maken, Schudden en Snelle bestelling.
• Zonder Stress: Geen tikkende timers, rustig tempo en offline speelbaar.

Download Cafe Tiles nu en begin je ontspannende koffie-avontuur!""",
        "screens": [
            {"badge": "ONTSPANNEND SPEL", "title": "MATCH 3 TEGELS!", "sub": "Heerlijke mahjongpuzzel"},
            {"badge": "GASTEN BEDIENEN", "title": "BEDIEN DE KLANTEN!", "sub": "Lever bestellingen en win fooi"},
            {"badge": "GROTE COMBO'S", "title": "MAAK STERKE COMBO'S!", "sub": "Benut boosters en gouden tegels"},
            {"badge": "CAFÉ INRICHTEN", "title": "RICHT JE CAFÉ IN!", "sub": "Creëer jouw droomkoffiezaak"},
            {"badge": "3-STERREN PREMIEM", "title": "VERDIEN 3 STERREN!", "sub": "Open kisten boordevol munten"},
            {"badge": "GASTENBOEK", "title": "GASTENALBUM!", "sub": "Ontmoet alle schattige bezoekers"}
        ]
    },
    {
        "code": "ar",
        "lang": "Arabic (العربية)",
        "region": "Saudi Arabia, UAE, Egypt, MENA",
        "title": "Cafe Tiles: مطابقة 3 بلاطات",
        "subtitle": "لغز ماهجونغ وتزيين المقهى",
        "short_desc": "طابق 3 بلاطات طعام لذيذة، اخدم الحيوانات اللطيفة وزين مقهى أحلامك المريح!",
        "keywords_ios": "بلاطات,مطابقة,ماهجونغ,الغاز,مقهى,تزيين,استرخاء,بدون نت,حيوانات,طعام,ذكاء,العاب مجانية",
        "primary_mid_keywords": ["لعبة مطابقة 3 بلاطات", "ماهجونغ توصيل طعام", "تزيين وتصميم مقهى", "العاب الغاز بدون انترنت", "العاب ذكاء هادئة"],
        "full_desc": """مرحبًا بك في Cafe Tiles – لعبة الألغاز الهادئة والممتعة لمطابقة 3 بلاطات في مقهى دافئ ومميز!

طابق 3 بلاطات طعام متشابهة (كرواسون، قهوة، برغر، دونات، وبيتزا)، واخدم زوارك من الحيوانات اللطيفة، واجمع العملات الذهبية لتجديد وتأثيث مقهى أحلامك!

☕ مميزات اللعبة:
• مطابقة ثلاثية ممتعة: اختر 3 أطباق متطابقة لتفريغ الصينية وإنهاء الطبقات.
• زبائن حيوانات ظريفة: اخدم الدب، الأرنب، القطة، الثعلب والباندا لتحصل على إكراميات سخية!
• تزيين وتجديد المقهى: اختر ورق الحائط، منصة الباريستا، نباتات الزينة والطاولات الأنيقة.
• معززات قوية: تراجع عن الحركة، اخلط البلاطات، أو استخدم الطلب العاجل لتحقيق ضربات متتالية.
• بدون ضغط زمني: العب بهدوء دون مؤقتات مزعجة، واللعبة تعمل بدون إنترنت (أوفلاين).

حمّل Cafe Tiles الآن وابدأ رحلتك الممتعة في عالم المقاهي والألغاز!""",
        "screens": [
            {"badge": "ألغاز مريحة", "title": "طابق 3 بلاطات!", "sub": "لغز ماهجونغ بالأطباق اللذيذة"},
            {"badge": "خدمة الزبائن", "title": "اخدم رواد المقهى!", "sub": "أنجز الطلبات واكسب الإكراميات"},
            {"badge": "كومبو مذهل", "title": "حقق ضربات متتالية!", "sub": "استعن بالمعززات والبلاط الذهبي"},
            {"badge": "ديكور أنيق", "title": "زيّن مقهى أحلامك!", "sub": "صمم أجمل كافيه دافئ"},
            {"badge": "مكافآت النجوم", "title": "احصد 3 نجوم!", "sub": "افتح الصناديق واجمع العملات"},
            {"badge": "ألبوم الأصدقاء", "title": "ألبوم الضيوف!", "sub": "تعرف على جميع الحيوانات اللطيفة"}
        ]
    },
    {
        "code": "hi-IN",
        "lang": "Hindi (हिन्दी)",
        "region": "India",
        "title": "Cafe Tiles: 3 टाइल मैच पहेली",
        "subtitle": "आरामदायक माहजोंग और कैफे सजावट",
        "short_desc": "3 स्वादिष्ट टाइल्स मिलाएं, प्यारे जानवरों को खाना परोसें और अपना कैफे सजाएं!",
        "keywords_ios": "टाइल,मैच,पहेली,माहजोंग,कैफे,सजावट,आरामदायक,ऑफ़लाइन,जानवर,खाना,दिमागी खेल,फ्री गेम",
        "primary_mid_keywords": ["3 टाइल मैच पहेली", "माहजोंग टाइल गेम", "कैफे सजाने वाला गेम", "ऑफ़लाइन माइंड रिलैक्स गेम", "दिमागी कसरत पहेली"],
        "full_desc": """Cafe Tiles में आपका स्वागत है - एक बेहद आरामदायक और मजेदार 3 टाइल मैच पहेली गेम!

स्वादिष्ट व्यंजनों की 3 एक जैसी टाइल्स का मिलान करें, प्यारे जानवरों के ऑर्डर पूरे करें और अपने सपनों के कैफे को सजाने के लिए ढेर सारे सिक्के कमाएं।

☕ गेम की खास बातें:
• मजेदार 3 टाइल मिलान: समोसे, बर्गर, कॉफी, डोनट्स और पिज्जा की 3 टाइल्स मिलाकर बोर्ड खाली करें।
• प्यारे पशु मेहमान: भालू, खरगोश, बिल्ली और पांडा को उनके पसंदीदा भोजन परोसें और बड़ी टिप पाएं!
• कैफे डेकोरेशन: सुंदर वॉलपेपर, कॉफी मशीन, मिठाई काउंटर और आकर्षक टेबल से कैफे सजाएं।
• पॉवरफुल बूस्टर्स: कठिन लेवल पार करने के लिए अनडू, शफ़ल और तुरंत ऑर्डर का इस्तेमाल करें।
• बिना किसी तनाव के खेलें: कोई समय सीमा नहीं! इंटरनेट के बिना (ऑफ़लाइन) कहीं भी खेलें।

अभी Cafe Tiles डाउनलोड करें और अपनी खुद की सुंदर कॉफी शॉप का आनंद लें!""",
        "screens": [
            {"badge": "आरामदायक पहेली", "title": "3 टाइलें मिलाएं!", "sub": "स्वादिष्ट भोजन से भरा माहजोंग"},
            {"badge": "मेहमानों की सेवा", "title": "ऑर्डर पूरे करें!", "sub": "प्यारे जानवरों से टिप पाएं"},
            {"badge": "शानदार कॉम्बो", "title": "बनाएं बड़े कॉम्बो!", "sub": "बूस्टर और गोल्डन टाइल का उपयोग"},
            {"badge": "कैफे मेकओवर", "title": "कैफे को सजाएं!", "sub": "सपनों का सुंदर कैफे तैयार करें"},
            {"badge": "3 स्टार जीत", "title": "जीतें 3 स्टार!", "sub": "सिक्कों से भरे संदूक खोलें"},
            {"badge": "दोस्तों की डायरी", "title": "मेहमानों का एल्बम!", "sub": "सभी प्यारे ग्राहकों से मिलें"}
        ]
    },
    {
        "code": "ms-MY",
        "lang": "Malay (Bahasa Melayu)",
        "region": "Malaysia, Brunei, Singapore",
        "title": "Cafe Tiles: Padankan 3 Jubin",
        "subtitle": "Teka-teki Mahjong & Hias Kafe",
        "short_desc": "Padankan 3 jubin makanan, layani haiwan comel dan hiasi kafe idaman yang santai!",
        "keywords_ios": "jubin,padankan,triple,mahjong,teka teki,kafe,hias,santai,luar talian,haiwan,makanan,otak",
        "primary_mid_keywords": ["padankan 3 jubin", "permainan mahjong santai", "hias kedai kopi kafe", "teka teki luar talian percuma", "game padan makanan comel"],
        "full_desc": """Selamat datang ke Cafe Tiles – permainan teka-teki padanan 3 jubin yang menenangkan di kafe idaman anda!

Padankan 3 jubin makanan yang lazat, layani pesanan tetamu haiwan yang comel, dan kumpulkan syiling untuk mengubah suai dan menghias kafe impian anda.

☕ CIRI-CIRI MENARIK:
• Padanan 3 Jubin Mengasyikkan: Ketik 3 kepingan kuih, kopi, burger dan piza untuk mengosongkan dulang.
• Tetamu Haiwan Comel: Jamu Beruang, Arnab, Kucing dan Panda untuk mengutip tip lumayan!
• Hias & Reka Bentuk Kafe: Naik taraf kertas dinding, kaunter kopi, rak pencuci mulut dan kerusi selesa.
• Pembantu Hebat: Gunakan fungsi Buat Asal, Kocok dan Pesanan Pantas untuk kombo luar biasa.
• Bebas Tekanan & Luar Talian: Tiada had masa yang tergesa-gesa, boleh dimainkan tanpa sambungan internet.

Muat turun Cafe Tiles hari ini dan nikmati saat-saat paling santai menguruskan kafe comel!""",
        "screens": [
            {"badge": "TEKA-TEKI SANTAI", "title": "PADANKAN 3 JUBIN!", "sub": "Mahjong makanan yang menyelerakan"},
            {"badge": "PESANAN TETAMU", "title": "LAYANI TETAMU HAIWAN!", "sub": "Siapkan hidangan & kumpul tip"},
            {"badge": "KOMBO HEBAT", "title": "CIPTA KOMBO BESAR!", "sub": "Gunakan penggalak & jubin emas"},
            {"badge": "HIASAN KAFE", "title": "HIASI KAFE IDAMAN!", "sub": "Bina suasana kedai kopi selesa"},
            {"badge": "BINTANG & GANJARAN", "title": "RAIH 3 BINTANG!", "sub": "Buka peti harta penuh syiling"},
            {"badge": "ALBUM KAWAN", "title": "ALBUM TETAMU!", "sub": "Koleksi semua pelanggan setia"}
        ]
    },
    {
        "code": "fil-PH",
        "lang": "Filipino / Tagalog",
        "region": "Philippines",
        "title": "Cafe Tiles: Match 3 Tile Laro",
        "subtitle": "Mahjong Puzzle & Ayos ng Cafe",
        "short_desc": "I-match ang 3 tiles, pagsilbihan ang mga hayop at pagandahin ang iyong cafe!",
        "keywords_ios": "tiles,match,triple,mahjong,puzzle,cafe,disenyo,relaks,offline,walang wifi,haywan,pagkain",
        "primary_mid_keywords": ["match 3 tiles laro", "mahjong connect tagalog", "magdisenyo ng cafe", "offline puzzle laro", "nakakarelaks na laro"],
        "full_desc": """Maligayang pagdating sa Cafe Tiles – ang pinaka-relaxing na match 3 tile puzzle game!

Pumasok sa iyong sariling maaliwalas na coffee shop: pagsamahin ang 3 magkaparehong tile ng pagkain, pagsilbihan ang mga cute na hayop, at kumita ng barya para ayusin at pagandahin ang iyong pangarap na cafe.

☕ MGA TAMPOK NG LARO:
• Nakakatuwang Triple Match: Pagtambalin ang 3 croissants, kape, burger, donut, at pizza para luminis ang board.
• Mga Cute na Kostumer: Pagsilbihan si Bear, Bunny, Cat, at Panda para makakuha ng malalaking tip!
• Pagandahin ang Cafe: Maglagay ng magagandang wallpaper, barista counter, dessert display, at halaman.
• Makapangyarihang Boosters: Gamitin ang Undo, Shuffle, at Rush Order para sa matataas na combo.
• Walang Timer & Offline: Maglaro nang payapa kahit walang internet connection.

I-download ang Cafe Tiles ngayon at simulan ang masayang kwento ng iyong cafe!""",
        "screens": [
            {"badge": "RELAXING PUZZLE", "title": "I-MATCH ANG 3 TILES!", "sub": "Masarap na mahjong puzzle"},
            {"badge": "KUTENG KOSTUMER", "title": "PAGSILBIHAN SILA!", "sub": "Kumpletuhin ang mga order"},
            {"badge": "MALALAKING COMBO", "title": "GUMAWA NG COMBO!", "sub": "Gamitin ang boosters & gold tiles"},
            {"badge": "AYUSIN ANG CAFE", "title": "PAGANDAHIN ANG CAFE!", "sub": "Gawin ang pangarap mong shop"},
            {"badge": "3 STARS NALALAPIT", "title": "MANALO NG 3 STARS!", "sub": "Buksan ang chests na may coins"},
            {"badge": "ALBUM NG KAIBIGAN", "title": "GUEST ALBUM!", "sub": "Kilalanin ang lahat ng suki"}
        ]
    },
    {
        "code": "uk-UA",
        "lang": "Ukrainian (Українська)",
        "region": "Ukraine",
        "title": "Cafe Tiles: Три Плитки Маджонг",
        "subtitle": "Затишне кафе та пазл три в ряд",
        "short_desc": "Збирай трійки страв, обслуговуй милих гостей та прикрашай затишну кав'ярню!",
        "keywords_ios": "три,плитки,маджонг,пазл,головоломка,кафе,кав'ярня,декор,без інтернету,релакс,тварини,офлайн",
        "primary_mid_keywords": ["три плитки маджонг", "головоломка три в ряд", "декор кав'ярні гра", "пазли без інтернету", "затишна гра релакс"],
        "full_desc": """Ласкаво просимо до Cafe Tiles — затишної та розслаблюючої головоломки «три плитки» в атмосфері теплої кав'ярні!

Знаходь по 3 однакові плитки зі смачними стравами, розбирай багаторівневі столи, радуй пухнастих звірят швидкими замовленнями та облаштовуй кав'ярню своєї мрії!

☕ ОСОБЛИВОСТІ ГРИ:
• Захопливий геймплей 3 плитки: збирай по 3 круасани, кави, бургери, піци та пончики.
• Милі гості-тварини: Ведмедик, Зайчик, Котик, Лисичка та Панда чекають на частування та дають щедрі чайові!
• Оновлення та декор: змінюй шпалери, стійку бариста, вітрини з десертами, рослини та затишні столики.
• Корисні бустери: використовуй «Скасування», «Перемішування» та «Термінове замовлення».
• Гра без стресу: жодних обмежень за часом, працює повністю без інтернету (офлайн).

Завантажуй Cafe Tiles прямо зараз та створюй найзатишніше кафе у світі!""",
        "screens": [
            {"badge": "ЗАТИШНИЙ ПАЗЛ", "title": "ЗБИРАЙ ТРІЙКИ!", "sub": "Смачний маджонг з улюбленими стравами"},
            {"badge": "ГОСТІ ТА ЗАМОВЛЕННЯ", "title": "ОБСЛУГОВУЙ ГОСТЕЙ!", "sub": "Виконуй замовлення за чайові"},
            {"badge": "ЯСКРАВІ КОМБО", "title": "РОБИ КОМБО!", "sub": "Використовуй бустери та золоті плитки"},
            {"badge": "ДЕКОР КАВ'ЯРНІ", "title": "ПРИКРАШАЙ КАФЕ!", "sub": "Створи затишний заклад своєї мрії"},
            {"badge": "ПЕРЕМОГИ ТА НАГОРОДИ", "title": "ЗБИРАЙ НАГОРОДИ!", "sub": "3 зірки, скрині та щедрі бонуси"},
            {"badge": "КОЛЕКЦІЯ ДРУЗІВ", "title": "АЛЬБОМ ГОСТЕЙ!", "sub": "Відкрий усіх милих звірят"}
        ]
    },
    {
        "code": "cs-CZ",
        "lang": "Czech (Čeština)",
        "region": "Czech Republic, Slovakia",
        "title": "Cafe Tiles: Spoj 3 Dlaždice",
        "subtitle": "Klidný Mahjong & Výzdoba Kávy",
        "short_desc": "Spoj 3 dlaždice jídla, obsluhuj roztomilá zvířátka a vyzdob si útulnou kavárnu!",
        "keywords_ios": "dlazdice,spojit,mahjong,puzzle,hlavolam,kavarna,dekorace,relax,bez internetu,zvirata,jidlo",
        "primary_mid_keywords": ["spoj 3 dlazdice", "mahjong spojovacka", "vyzdoba kavarny hra", "odpocinkovy hlavolam offline", "hry se zviratky zdarma"],
        "full_desc": """Vítejte v Cafe Tiles – pohodové a uklidňující logické hře se spojováním 3 dlaždic v prostředí voňavé kavárny!

Spojujte 3 stejné dlaždice lahodného jídla, vyčistěte hrací stůl, servírujte objednávky milým zvířecím hostům a získávejte mince na renovaci kavárny svých snů.

☕ HLAVNÍ PŘEDNOSTI:
• Oblíbený princip spoj 3: Klepněte na 3 croissanty, kávu, hamburgery nebo koblihy a vyčistěte tác.
• Roztomilí zvířecí návštěvníci: Medvěd, Králíček, Kočka a Panda vás odmění štědrým dýškem!
• Vylepšování kavárny: Pořiďte nové tapety, barový pult, vitríny na dorty a pohodlná křesla.
• Silné nápovědy: Využijte tah zpět, zamíchání a bleskovou objednávku pro vysoká komba.
• Bez stresu a časovačů: Hrajte svým vlastním tempem, plně funkční i offline bez wifi.

Stáhněte si Cafe Tiles ještě dnes a zažijte dokonalý relax u šálku virtuální kávy!""",
        "screens": [
            {"badge": "POHODOVÝ HLAVOLAM", "title": "SPOJ 3 DLAŽDICE!", "sub": "Lahodný mahjong plný dobrot"},
            {"badge": "OBJEDNÁVKY A DÝŠKA", "title": "OBSLUHUJ HOSTY!", "sub": "Plň přání zvířátek za odměny"},
            {"badge": "SKVĚLÁ KOMBA", "title": "TVOŘ VELKÁ KOMBA!", "sub": "Používej pomůcky a zlaté dlaždice"},
            {"badge": "DESIGN KAVÁRNY", "title": "VYZDOB SI KAVÁRNU!", "sub": "Navrhni si útulný podnik snů"},
            {"badge": "3 HVĚZDY", "title": "ZÍSKEJ 3 HVĚZDY!", "sub": "Otevírej truhly plné mincí"},
            {"badge": "PAMĚTNÍK", "title": "ALBUM PŘÁTEL!", "sub": "Poznej všechny věrné zákazníky"}
        ]
    },
    {
        "code": "ro-RO",
        "lang": "Romanian (Română)",
        "region": "Romania, Moldova",
        "title": "Cafe Tiles: Potrivește 3 Piese",
        "subtitle": "Mahjong Zen & Decor Cafenea",
        "short_desc": "Potrivește 3 piese, servește animale simpatice și renovează propria cafenea!",
        "keywords_ios": "piese,potriveste,triple,mahjong,puzzle,cafenea,decor,relaxare,fara internet,animale,mancare",
        "primary_mid_keywords": ["potriveste 3 piese", "puzzle mahjong relaxant", "decor cafenea joc", "jocuri logice fara internet", "animale dragute potrivire"],
        "full_desc": """Bun venit la Cafe Tiles – cel mai relaxant și primitor joc puzzle de tip potrivește 3 piese!

Intră în cafeneaua ta cochetă: unește 3 piese cu mâncăruri delicioase, servește animăluțe adorabile și câștigă bănuți de aur pentru a-ți amenaja cafeneaua preferată.

☕ CARACTERISTICI PRINCIPALE:
• Conectare Triplă Captivantă: Potrivește 3 croissante, cești de cafea, burgeri și gogoși pentru a goli tava.
• Clienți Animale Drăgălașe: Servește Ursul, Iepurașul, Pisica și Panda pentru a primi bacșișuri generoase!
• Decor & Amenajare: Schimbă tapetul, tejgheaua de barista, vitrina de prăjituri și plantele verzi.
• Ajutoare Puternice: Folosește Anulare, Amestecare și Comandă Rapidă pentru a debloca orice nivel.
• Fără Presiune de Timp: Relaxează-te fără cronometre stresante, funcționează perfect offline.

Descarcă Cafe Tiles acum și creează cel mai primitor colț de relaxare!""",
        "screens": [
            {"badge": "PUZZLE RELAXANT", "title": "POTRIVEȘTE 3 PIESE!", "sub": "Mahjong savuros cu bunătăți"},
            {"badge": "SERVIRE CLIENȚI", "title": "SERVEȘTE OASPEȚII!", "sub": "Finalizează comenzi pentru bacșiș"},
            {"badge": "COMBO-URI MARI", "title": "FĂ COMBO-URI!", "sub": "Profită de boostere și piese de aur"},
            {"badge": "DESIGN INTERIOR", "title": "DECOREAZĂ CAFENAUA!", "sub": "Creează localul visurilor tale"},
            {"badge": "3 STELE NOROCOASE", "title": "CÂȘTIGĂ 3 STELE!", "sub": "Deschide cufere cu monede"},
            {"badge": "ALBUM DE AMINTIRI", "title": "ALBUMUL PRIETENILOR!", "sub": "Colecționează toți oaspeții simpatici"}
        ]
    },
    {
        "code": "hu-HU",
        "lang": "Hungarian (Magyar)",
        "region": "Hungary",
        "title": "Cafe Tiles: Párosíts 3 Lapkát",
        "subtitle": "Nyugtató Mahjong & Kávézó Dísz",
        "short_desc": "Párosíts 3 lapkát, szolgálj ki cuki vendégeket és díszítsd fel álom kávézódat!",
        "keywords_ios": "lapka,parosits,harom,mahjong,kirako,kavezo,diszites,nyugtato,offline,allatok,etel,logikai",
        "primary_mid_keywords": ["parosits 3 lapkat", "mahjong kirakos jatek", "kavezo berendezes jatek", "nyugtato logikai jatek offline", "cuki allatos jatekok"],
        "full_desc": """Üdvözöl a Cafe Tiles – a legbékésebb és leghangulatosabb 3 lapkás párosító kirakós játék!

Lépj be saját meleg hangulatú kávéházadba: keress 3 egyforma finom étellapkát, szolgáld ki a kedves állatvendégeket, és gyűjts érméket álmaid kávézójának felújítására.

☕ AMIT IMÁDNI FOGSZ BENNE:
• Szórakoztató 3-as Párosítás: Válassz ki 3 croissant-t, kávét, hamburgert vagy fánkot a tálca ürítéséhez.
• Bájos Állatvendégek: Maci, Nyuszi, Cica és Panda hálás borravalóval jutalmaznak!
• Kávézó Díszítés: Újítsd meg a tapétát, a pultot, a süteményes vitrint és a virágokat.
• Hasznos Segítségek: Használd a Visszavonás, Keverés és Gyorsrendelés bónuszokat.
• Időkorlát Nélkül: Semmi stressz, nincs visszaszámlálás, teljesen offline is játszható.

Töltsd le a Cafe Tiles-t most, és élvezd a kellemes fejtörők örömét!""",
        "screens": [
            {"badge": "NYUGTATÓ FEJTÖRŐ", "title": "PÁROSÍTS 3 LAPKÁT!", "sub": "Ínycsiklandó ételek mahjongja"},
            {"badge": "VENDÉGLÁTÁS", "title": "SZOLGÁLD KI ŐKET!", "sub": "Teljesíts rendeléseket borravalóért"},
            {"badge": "NAGY KOMBÓK", "title": "ÉRJ EL KOMBÓKAT!", "sub": "Használj bónuszokat és arany lapkát"},
            {"badge": "BELSŐ ÉPÍTÉSZET", "title": "DÍSZÍTSD KÁVÉZÓDAT!", "sub": "Alakítsd ki saját hangulatos helyed"},
            {"badge": "3 CSILLAGOS SIKER", "title": "SZEREZZ 3 CSILLAGOT!", "sub": "Nyiss érmékkel teli ládákat"},
            {"badge": "BARÁTI ALBUM", "title": "VENDÉG ALBUM!", "sub": "Ismerd meg az összes cuki látogatót"}
        ]
    },
    {
        "code": "sv-SE",
        "lang": "Swedish (Svenska)",
        "region": "Sweden, Nordic",
        "title": "Cafe Tiles: Matcha 3 Brickor",
        "subtitle": "Zen Mahjong & Kaféinredning",
        "short_desc": "Matcha 3 matbrickor, servera söta djur och inred ditt alldeles egna mysiga kafé!",
        "keywords_ios": "brickor,matcha,triple,mahjong,pussel,kafe,inredning,avkopplande,offline,djur,mat,hjarnpaus",
        "primary_mid_keywords": ["matcha 3 brickor", "mahjong pussel mat", "inreda kafe spel", "avkopplande tankenotter offline", "sota djur pussel"],
        "full_desc": """Välkommen till Cafe Tiles – det mest avkopplande och mysiga pusselspelet där du matchar 3 brickor!

Kliv in i ditt eget charmiga kafé: matcha 3 likadana matbrickor, servera gulliga djurgäster och tjäna mynt för att renovera och inreda ditt drömkafé.

☕ SPELFAVORITER:
• Beroendeframkallande Match 3: Pussla ihop 3 croissanter, kaffekoppar, munkar och hamburgare för att rensa brickan.
• Gulliga Djurbesökare: Björn, Kanin, Katt och Panda belönar dig med generös dricks!
• Inred Kaféet: Välj fina tapeter, baristadiskar, tårtmontrar, växter och bekväma stolar.
• Kraftfulla Boosters: Ångra drag, blanda om brickorna och använd snabborder vid kniviga lägen.
• Helt Utan Stress: Inga tidtagare eller stressmoment – fungerar klockrent offline.

Ladda ner Cafe Tiles idag och koppla av med en härlig fika-stämning!""",
        "screens": [
            {"badge": "AVKOPPLANDE PUSSEL", "title": "MATCHA 3 BRICKOR!", "sub": "Mumsigt mahjongpussel med fika"},
            {"badge": "GÄSTER & DRICKS", "title": "SERVERA GÄSTERNA!", "sub": "Slutför beställningar och få dricks"},
            {"badge": "STORSINTA KOMBOS", "title": "SKAPA STORA KOMBOS!", "sub": "Utnyttja boosters & guldbrickor"},
            {"badge": "KAFÉINREDNING", "title": "INRED DITT KAFÉ!", "sub": "Skapa ditt mysiga drömställe"},
            {"badge": "3 STJÄRNOR", "title": "VINN 3 STJÄRNOR!", "sub": "Öppna kistor fulla med mynt"},
            {"badge": "VÄNNEALBUM", "title": "GÄSTALBUM!", "sub": "Samla alla söta djurbesökare"}
        ]
    },
    {
        "code": "el-GR",
        "lang": "Greek (Ελληνικά)",
        "region": "Greece, Cyprus",
        "title": "Cafe Tiles: Παζλ 3 Πλακιδίων",
        "subtitle": "Zen Mahjong & Διακόσμηση Καφέ",
        "short_desc": "Ταίριαξε 3 πλακίδια φαγητού, σέρβιρε ζωάκια και διακόσμησε το ζεστό καφέ σου!",
        "keywords_ios": "πλακιδια,ταιριασμα,mahjong,παζλ,γριφος,καφε,διακοσμηση,χαλαρωση,χωρις ιντερνετ,ζωα,φαγητο",
        "primary_mid_keywords": ["ταιριαξε 3 πλακιδια", "παζλ mahjong φαγητο", "διακοσμηση καφετεριας παιχνιδι", "παιχνιδια χαλαρωσης χωρις ιντερνετ", "γριφοι με ζωα"],
        "full_desc": """Καλώς ήρθατε στο Cafe Tiles – το πιο χαλαρωτικό και ζεστό παιχνίδι παζλ ταιριάσματος 3 πλακιδίων!

Μπείτε στη δική σας φιλόξενη καφετέρια: ταιριάξτε 3 ίδια πλακίδια νόστιμων φαγητών, εξυπηρετήστε γλυκά ζωάκια και κερδίστε νομίσματα για να διακοσμήσετε το καφέ των ονείρων σας.

☕ ΒΑΣΙΚΑ ΧΑΡΑΚΤΗΡΙΣΤΙΚΑ:
• Απολαυστικό Ταίριασμα 3: Επιλέξτε 3 κρουασάν, καφέδες, μπέργκερ και ντόνατ για να καθαρίσετε το ταμπλό.
• Χαριτωμένοι Πελάτες: Ο Αρκούδος, το Κουνελάκι, η Γατούλα και το Πάντα σας περιμένουν με γενναιόδωρα φιλοδωρήματα!
• Διακόσμηση & Ανακαίνιση: Αλλάξτε ταπετσαρίες, πάγκους μπαρίστα, βιτρίνες γλυκών και φυτά.
• Χρήσιμα Βοηθήματα: Αναίρεση, Ανακάτεμα και Γρήγορη Παραγγελία για εντυπωσιακά κόμπο.
• Χωρίς Άγχος & Χρονόμετρα: Παίξτε με τον δικό σας ρυθμό, ιδανικό και εκτός σύνδεσης (offline).

Κατεβάστε το Cafe Tiles τώρα και απολαύστε ατελείωτες στιγμές ηρεμίας και διασκέδασης!""",
        "screens": [
            {"badge": "ΧΑΛΑΡΩΤΙΚΟ ΠΑΖΛ", "title": "ΤΑΙΡΙΑΞΕ 3 ΠΛΑΚΙΔΙΑ!", "sub": "Νόστιμο mahjong με λιχουδιές"},
            {"badge": "ΕΞΥΠΗΡΕΤΗΣΗ", "title": "ΣΕΡΒΙΡΕ ΤΟΥΣ ΠΕΛΑΤΕΣ!", "sub": "Ολοκλήρωσε παραγγελίες για tips"},
            {"badge": "ΕΚΠΛΗΚΤΙΚΑ COMBO", "title": "ΚΑΝΕ ΜΕΓΑΛΑ ΚΟΜΠΟ!", "sub": "Ενεργοποίησε boosters & χρυσά πλακίδια"},
            {"badge": "ΔΙΑΚΟΣΜΗΣΗ ΧΩΡΟΥ", "title": "ΔΙΑΚΟΣΜΗΣΕ ΤΟ ΚΑΦΕ!", "sub": "Φτιάξε το στέκι των ονείρων σου"},
            {"badge": "3 ΑΣΤΕΡΙΑ", "title": "ΚΕΡΔΙΣΕ 3 ΑΣΤΕΡΙΑ!", "sub": "Άνοιξε σεντούκια με νομίσματα"},
            {"badge": "ΛΕΥΚΩΜΑ ΦΙΛΩΝ", "title": "ΑΛΜΠΟΥΜ ΕΠΙΣΚΕΠΤΩΝ!", "sub": "Γνώρισε όλα τα αξιαγάπητα ζωάκια"}
        ]
    }
]

# Validation
errors = []
for item in DATA:
    code = item["code"]
    t = item["title"]
    s = item["subtitle"]
    sd = item["short_desc"]
    kw = item["keywords_ios"]

    if len(t) > 30:
        errors.append(f"[{code}] Title exceeds 30 chars ({len(t)}): '{t}'")
    if len(s) > 30:
        errors.append(f"[{code}] Subtitle exceeds 30 chars ({len(s)}): '{s}'")
    if len(sd) > 80:
        errors.append(f"[{code}] Short desc exceeds 80 chars ({len(sd)}): '{sd}'")
    if len(kw) > 100:
        errors.append(f"[{code}] iOS Keywords exceed 100 chars ({len(kw)}): '{kw}'")
    if len(item["screens"]) != 6:
        errors.append(f"[{code}] Expected 6 screens, got {len(item['screens'])}")

if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print("  -", e)
    raise SystemExit(1)
else:
    print(f"Validation PASSED! All {len(DATA)} languages strictly conform to store character limits.")

# 1. Output JSON
os.makedirs("docs", exist_ok=True)
json_path = os.path.join("docs", "aso_top30.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(DATA, f, ensure_ascii=False, indent=2)
print(f"Saved JSON database: {json_path}")

# 2. Output comprehensive Markdown reference
md_path = os.path.join("docs", "ASO_TOP30.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("# Cafe Tiles: Международная ASO-база на Топ-30 языков мира\n\n")
    f.write("> Оптимизировано под региональные рынки Google Play и Apple App Store с фокусом на **среднечастотные поисковые запросы** (tile match, mahjong connect, cafe decor, relax offline).\n\n")
    f.write("## 📊 Сводная таблица параметров (Limits: Title ≤ 30, Subtitle ≤ 30, Short Desc ≤ 80, iOS Keywords ≤ 100)\n\n")
    f.write("| # | Язык / Код | Заголовок (Title) | Подзаголовок (Subtitle) | Длина короткого описания | Длина iOS Keywords |\n")
    f.write("|---|---|---|---|---|---|\n")
    for i, item in enumerate(DATA, 1):
        f.write(f"| {i} | **{item['lang']}** (`{item['code']}`) | `{item['title']}` ({len(item['title'])}) | `{item['subtitle']}` ({len(item['subtitle'])}) | {len(item['short_desc'])}/80 | {len(item['keywords_ios'])}/100 |\n")
    f.write("\n---\n\n")

    f.write("## 🌍 Подробные метаданные по языкам и регионам\n\n")
    for i, item in enumerate(DATA, 1):
        f.write(f"### {i}. {item['lang']} (`{item['code']}`) — {item['region']}\n\n")
        f.write(f"- **Google Play & iOS Title** (`≤ 30`): `{item['title']}`\n")
        f.write(f"- **iOS Subtitle** (`≤ 30`): `{item['subtitle']}`\n")
        f.write(f"- **Google Play Short Description** (`≤ 80`): `{item['short_desc']}`\n")
        f.write(f"- **iOS Keywords Field** (`≤ 100`, без пробелов после запятых): `{item['keywords_ios']}`\n")
        f.write(f"- **Ключевые среднечастотные запросы (Mid-Tail Strategy)**: `{', '.join(item['primary_mid_keywords'])}`\n\n")
        f.write("#### 📸 Локализованные подписи к 6 ASO-скриншотам:\n")
        for s_idx, sc in enumerate(item["screens"], 1):
            f.write(f"  - **Слайд {s_idx}**: `[{sc['badge']}]` **{sc['title']}** — *{sc['sub']}*\n")
        f.write("\n#### 📝 Полное описание (Full Description):\n```text\n")
        f.write(item["full_desc"].strip())
        f.write("\n```\n\n---\n\n")

print(f"Saved Markdown documentation: {md_path}")
