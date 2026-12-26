# Cafe Tiles — тексты карточки для Яндекс Игр

Готовые тексты для полей «Страница игры» в Консоли разработчика Яндекс Игр на 6 языках: русский, английский, турецкий, немецкий, испанский, португальский. Источник данных для автоматизации — `docs/yandex_games.json`.

## Автозаполнение карточки

Для автоматического переноса текстов в черновик Консоли подготовлены файлы `docs/yandex_autofill/store-listing-<lang>.json` (собираются командой `node tools/gen_yandex_store.js`). Они совместимы со скриптом [Nioris/yg-autofill](https://github.com/Nioris/yg-autofill):

1. Откройте черновик игры в Консоли Яндекс Игр на вкладке **Страница игры**.
2. Откройте DevTools → **Console**, вставьте содержимое `docs/yandex_autofill/yg-autofill.js` (пропатченная копия YG Autofill v12.0-cafe.3 из [Nioris/yg-autofill](https://github.com/Nioris/yg-autofill), поддерживает новые подписи полей, меню «Ещё», Gravity UI-попапы и пропуск пустых доп. полей).
3. В появившейся панели нажмите **«Загрузить store-listing-*.json»** и выберите все 6 файлов из `docs/yandex_autofill/`.
4. «Категории», «Теги» и «Ключевые слова» лучше оставить выключенными (в JSON только тексты); если они включены, скрипт пропустит их с пометкой «в JSON нет значений».
5. Нажмите **«Проверить поля страницы»**, затем **«Заполнить все языки»**.
6. Проверьте журнал и форму и сохраните черновик вручную — скрипт не нажимает «Сохранить» и не отправляет игру на модерацию.

Подробнее — в [docs/yandex_autofill/README.md](yandex_autofill/README.md). YG Autofill — сторонний инструмент, исполняемый в DevTools с правами страницы; берите его только из официального репозитория.

## Лимиты полей (Консоль Яндекс Игр)

| Поле | Требование | Как проверено |
|---|---|---|
| Название | до 50 символов, с заглавной буквы, без CAPS и слов «free»/«бесплатно» | 22–34 символа; к `Cafe Tiles` добавлен локализованный подзаголовок «Уютная кофейня». Название в карточке должно совпадать с названием на обложке, в промо и в игре (п. 5.1.3) |
| Короткое описание | до 70 символов, с заглавной буквы, без названия игры, слов «бесплатная»/«на русском языке» и кавычек вокруг всего текста | 67–70 символов |
| Описание для SEO | 50–160 символов, начинается с ключевого слова, есть выгода и призыв к действию, заканчивается `.` или `!`, без символов `( = / \ + _` | 138–148 символов |
| Об игре | 100–1000 символов | 990–998 символов |
| Как играть | 100–1000 символов | 975–997 символов |

Тексты описывают актуальную игру для браузера Яндекс Игр: 151 уровень, 8 гостей-животных, 12 блюд, 7 категорий декора по 3 ступени, бустеры «Отмена» / «Перемешать» / «Срочный заказ», комбо, золотые плитки, блюда под колпаками, VIP-гости, задания шефа, звёздный сундук, подарки за время игры и кафе-альбом. Упоминаний офлайн-режима, скачивания и установки нет — игра запускается в браузере.

Название локализовано: к `Cafe Tiles` добавлен подзаголовок «Уютная кофейня» и его смысловые переводы: Cozy Coffee Shop, Sıcak Kafe, Gemütliches Kaffeehaus, Cafetería Acogedora, Cafeteria Aconchegante. В «Об игре» и «Как играть» оно везде используется полностью, в кавычках, без сокращения до `Cafe Tiles`. В «Коротком описании» и «Описании для SEO» название намеренно не дублируется — этого требуют правила Яндекс Игр для этих полей. По п. 5.1.3 название в карточке должно совпадать с названием на обложке, в промоматериалах и в игре — при смене названия обновите обложку и при необходимости экран/название в игре.

## Сводка по длинам

| Язык | Название | Короткое | SEO | Об игре | Как играть |
|---|---:|---:|---:|---:|---:|
| Русский (ru) | 26/50 | 67/70 | 144/160 | 994/1000 | 975/1000 |
| English (en) | 28/50 | 70/70 | 147/160 | 991/1000 | 991/1000 |
| Türkçe (tr) | 22/50 | 68/70 | 148/160 | 998/1000 | 994/1000 |
| Deutsch (de) | 34/50 | 67/70 | 141/160 | 990/1000 | 987/1000 |
| Español (es) | 31/50 | 70/70 | 139/160 | 992/1000 | 986/1000 |
| Português (pt) | 34/50 | 67/70 | 138/160 | 992/1000 | 997/1000 |

---

## Русский (ru)

### Название (26/50)

```text
Cafe Tiles: Уютная кофейня
```

### Короткое описание (67/70)

```text
Собирай тройки блюд, обслуживай милых гостей и украшай уютное кафе!
```

### Описание для SEO (144/160)

```text
Три плитки с едой в уютной кофейне: собирайте вкусные тройки, обслуживайте милых зверей и украшайте кафе мечты прямо в браузере. Начните играть!
```

### Об игре (994/1000)

```text
Добро пожаловать в "Cafe Tiles: Уютная кофейня" — спокойную головоломку с плитками в уютной кофейне, без спешки и штрафов.

На слоистом столе ждут круассаны, бургеры, пицца, пончики, кофе и десерты. Берите свободные верхние плитки и собирайте по три одинаковых блюда на поднос: такой заказ сразу уйдёт гостю и принесёт двойные монеты с чаевыми, а тройка без заказа тоже даст монеты с витрины.

В кафе приходят восемь милых зверей: кот, медведь, зайка, панда, лис, жабка, поросёнок и пингвин. Гости не остаются без заказа: терпение влияет только на размер чаевых. Впереди 151 уровень с новыми блюдами, раскладками, золотыми плитками, колпаками и VIP-гостями.

Тратьте монеты на декор кафе: обои, стойку, свет, растения, столики, десерты и цветы. Каждое улучшение повышает доход, а задания шефа, комбо, звёздный сундук, подарки за время игры и кафе-альбом с сердцами и звёздами дают новые цели.

Играйте в браузере на компьютере или телефоне в портретной или альбомной ориентации — без установки.
```

### Как играть (975/1000)

```text
В игре "Cafe Tiles: Уютная кофейня" цель уровня — очистить стол, поднос и полку от всех плиток.

1. Плитки лежат слоями; брать можно только не перекрытые сверху.
2. Плитка встаёт на поднос на 7 мест. Соберите три одинаковых блюда, и они исчезнут. Если блюдо заказал гость, тройка уйдёт ему и принесёт двойные монеты и чаевые. Без заказа блюдо отправится на витрину и тоже даст монеты.
3. У стойки ждут до трёх гостей. За заказы дают больше монет и звёзд: три звезды — за уровень, где почти все тройки ушли гостям.
4. Блюда под колпаками открываются, когда плитка освобождается. Золотые плитки в тройке приносят дополнительный доход.
5. Собирайте тройки подряд, чтобы поддерживать комбо и получать бонусные монеты.

Если на подносе 7 плиток без тройки, начнётся завал на кухне. Шеф освободит три плитки на полку — вернуть их можно тапом. В сложный момент помогут бустеры «Отмена», «Перемешать» и «Срочный заказ». За победу дают монеты и звёзды, которые идут на украшение кафе.
```

---

## English (en)

### Название (28/50)

```text
Cafe Tiles: Cozy Coffee Shop
```

### Короткое описание (70/70)

```text
Match triple food tiles, serve cute guests and design your dream cafe!
```

### Описание для SEO (147/160)

```text
Triple tile match with a cozy cafe twist: match food tiles, serve cute animal guests and decorate your dream coffee shop in your browser. Play now!
```

### Об игре (991/1000)

```text
Welcome to "Cafe Tiles: Cozy Coffee Shop", a calm tile-matching puzzle in a cozy coffee shop with no rush or penalties.

Layered tables hold tasty dishes: croissants, burgers, pizza, donuts, coffee and other treats. Pick only uncovered tiles and put three identical dishes on the tray to complete a guest's order. Orders pay double coins and tips, while an unordered trio still earns coins from the display case.

Eight charming animal guests visit the cafe: Cat, Bear, Bunny, Panda, Fox, Frog, Pig and Penguin. They never leave unserved: patience only affects tips. Enjoy 151 levels with new dishes, layouts, golden tiles, cloches and VIP guests.

Spend coins on cafe decor: wallpaper, counter, lights, plants, tables, desserts and flowers. Every upgrade boosts income, while chef's tasks, combos, the star chest, playtime gifts and the cafe album with guest hearts and dish stars add goals and rewards.

Play in your browser on desktop or mobile, in portrait or landscape, with no install.
```

### Как играть (991/1000)

```text
In "Cafe Tiles: Cozy Coffee Shop", clear every tile from the table, tray and shelf to finish the level.

1. Tiles lie in layers on the table. You can take a tile only if no tile above covers it.
2. A tile goes onto the 7-slot tray. Match three identical dishes to clear them. If a guest ordered it, the trio goes to them and earns double coins plus a tip. Without an order, it moves to the display case and still earns coins.
3. Up to three guests wait at the counter. Complete orders for more coins and stars: you get three stars when almost all trios go to guests.
4. Dishes under cloches are revealed when their tile becomes free. Golden tiles in a trio give bonus coins.
5. Match trios quickly in a row to keep a combo going and earn extra coins.

If the tray fills with 7 tiles and no match, the kitchen jams. The chef moves three tiles to the shelf; tap them to bring them back. When you need help, use Undo, Shuffle and Rush Order. Winning earns coins and stars to decorate your cafe.
```

---

## Türkçe (tr)

### Название (22/50)

```text
Cafe Tiles: Sıcak Kafe
```

### Короткое описание (68/70)

```text
Lezzetli taşları eşle, sevimli misafirlere servis yap, kafeni süsle!
```

### Описание для SEO (148/160)

```text
Üçlü taş eşleme keyfi sıcak bir kafede: yemek taşlarını eşleştir, sevimli hayvanlara servis yap ve hayalindeki kafeyi tarayıcıda süsle. Hemen başla!
```

### Об игре (998/1000)

```text
"Cafe Tiles: Sıcak Kafe" oyununa hoş geldiniz: sıcak bir kafede geçen, aceleye ve cezalara yer olmayan huzurlu bir taş eşleme bulmacası.

Katmanlı masalarda kruvasan, burger, pizza, donut, kahve ve birçok lezzetli yemek taşı durur. Üstteki boş taşları alın, üç aynı yemeği tepsiye koyup misafir siparişini tamamlayın. Siparişler iki kat altın ve bahşiş kazandırır; siparişsiz üçlü vitrinden altın getirir.

Kafeye sekiz sevimli hayvan gelir: Kedi, Ayı, Tavşan, Panda, Tilki, Kurbağa, Domuz ve Penguen. Misafirler hizmet almadan gitmez: sabır yalnızca bahşişi etkiler. Yeni yemekler, dizilimler, altın taşlar, kapak altı yemekler ve VIP misafirlerle 151 seviye sizi bekliyor.

Altınlarınızı kafe süslemeye harcayın: duvar kağıdı, tezgah, ışıklar, bitkiler, masalar, tatlılar ve çiçekler. Her geliştirme geliri artırır; şef görevleri, kombolar, yıldız sandığı, oyun süresi hediyeleri ve kafe albümü ödüller sunar.

Bilgisayar veya telefonda tarayıcıdan oynayın; dikey veya yatay çalışır, kurulum yok.
```

### Как играть (994/1000)

```text
"Cafe Tiles: Sıcak Kafe" oyununda amaç, masadaki, tepsideki ve raftaki tüm taşları temizlemek.

1. Taşlar masada katmanlar halinde durur; yalnızca üzerini örten taş olmayanları alabilirsiniz.
2. Alınan taş 7 yuvalı tepsiye gider. Üç aynı yemeği eşleştirince tepside kaybolurlar. Misafir o yemeği sipariş ettiyse üçlü ona gider, iki kat altın ve bahşiş kazandırır. Sipariş yoksa yemek vitrine gider ve yine altın getirir.
3. Tezgahta en fazla üç misafir bekler. Altın ve yıldız için siparişleri tamamlayın: üçlülerin neredeyse tamamı misafirlere gidince üç yıldız alırsınız.
4. Kapak altındaki yemekler, taşları serbest kalınca açılır. Tamamlanan üçlüdeki altın taşlar ekstra altın verir.
5. Komboyu sürdürmek ve bonus altın kazanmak için üçlüleri art arda eşleştirin.

Tepsi eşleşmeyen 7 taşla dolarsa mutfak tıkanır. Şef üç taşı rafa koyar; dokunarak geri alabilirsiniz. Zorlandığınızda Geri al, Karıştır ve Acil sipariş yardımcı olur. Kazandığınız altın ve yıldızları kafe süslemeye harcayın.
```

---

## Deutsch (de)

### Название (34/50)

```text
Cafe Tiles: Gemütliches Kaffeehaus
```

### Короткое описание (67/70)

```text
Finde 3 gleiche Kacheln, bediene süße Gäste und gestalte dein Café!
```

### Описание для SEO (141/160)

```text
Kacheln kombinieren im gemütlichen Café: Finde Dreier, bediene süße Tiergäste und gestalte dein Traumcafé direkt im Browser. Spiel jetzt los!
```

### Об игре (990/1000)

```text
Willkommen bei "Cafe Tiles: Gemütliches Kaffeehaus" — einem ruhigen Kachel-Puzzle ohne Eile und Strafen.

Auf den Tischen liegen Croissants, Burger, Pizza, Donuts, Kaffee und mehr. Nimm nur freie obere Kacheln und lege drei gleiche Gerichte aufs Tablett, um eine Bestellung zu erfüllen. Bestellungen zahlen doppelte Münzen plus Trinkgeld; Dreier ohne Bestellung bringen Münzen aus der Vitrine.

Acht Tiere besuchen das Café: Katze, Bär, Hase, Panda, Fuchs, Frosch, Schwein und Pinguin. Sie gehen nie unbedient: Geduld beeinflusst nur die Höhe des Trinkgelds. Dich erwarten 151 Level mit neuen Gerichten, Anordnungen, goldenen Kacheln, Hauben und VIP-Gästen.

Kaufe Deko: Tapete, Theke, Lampen, Pflanzen, Tische, Desserts und Blumen. Jede Verbesserung erhöht deine Einnahmen; Aufgaben des Kochs, Kombos, Sternentruhe, Spielzeit-Geschenke und das Café-Album mit Herzen und Sternen bringen Abwechslung.

Spiele im Browser am Computer oder Handy, im Hoch- oder Querformat und ohne Installation.
```

### Как играть (987/1000)

```text
In "Cafe Tiles: Gemütliches Kaffeehaus": Räume alle Kacheln vom Tisch, Tablett und Regal und schließe das Level ab.

1. Kacheln liegen in Schichten. Nimm nur eine Kachel, die nicht von einer darüber verdeckt wird.
2. Eine Kachel landet auf dem 7-Plätze-Tablett. Drei gleiche Gerichte verschwinden und gehen, falls bestellt, zum Gast: doppelte Münzen plus Trinkgeld. Sonst gibt es in der Vitrine trotzdem Münzen.
3. An der Theke warten bis zu drei Gäste. Erfülle ihre Bestellungen für mehr Münzen und Sterne: Drei Sterne gibt es, wenn fast alle Dreier zu Gästen gehen.
4. Gerichte unter Hauben erscheinen, sobald ihre Kachel frei ist. Goldene Kacheln in einem Dreier geben Extra-Münzen.
5. Kombiniere Dreier schnell für eine Kombo und Extramünzen.

Füllt sich das Tablett mit 7 Kacheln ohne Dreier, gibt es Küchenchaos. Der Koch legt drei Kacheln ins Regal; per Tipp holst du sie zurück. Bei Bedarf helfen Zurück, Mischen und Eilauftrag. Siege bringen Münzen und Sterne für die Café-Deko.
```

---

## Español (es)

### Название (31/50)

```text
Cafe Tiles: Cafetería Acogedora
```

### Короткое описание (70/70)

```text
¡Junta 3 fichas de comida, atiende a lindos clientes y decora tu café!
```

### Описание для SEO (139/160)

```text
Puzzle de fichas de comida en una cafetería acogedora: junta tríos, atiende animales adorables y decora tu café en el navegador. ¡Juega ya!
```

### Об игре (992/1000)

```text
Bienvenido a "Cafe Tiles: Cafetería Acogedora", un puzle de fichas tranquilo, sin prisas ni penalizaciones.

Las mesas tienen capas de platos ricos: cruasanes, hamburguesas, pizza, donuts, café y más. Toma solo las fichas libres de arriba y junta tres platos iguales en la bandeja para completar un pedido. Los pedidos pagan el doble de monedas y propinas; un trío sin pedido también da monedas en la vitrina.

Ocho animales visitan el café: Gato, Oso, Conejo, Panda, Zorro, Rana, Cerdito y Pingüino. Nunca quedan sin servicio: la paciencia solo cambia la propina. Hay 151 niveles con nuevos platos, diseños, fichas doradas, platos bajo campanas y clientes VIP.

Decora el café con monedas: papel pintado, mostrador, luces, plantas, mesas, postres y flores. Cada mejora sube ingresos; tareas del chef, combos, cofre de estrellas, regalos por jugar y el álbum con corazones y estrellas dan metas y premios.

Juega en el navegador en PC o teléfono, en vertical u horizontal y sin instalar nada.
```

### Как играть (986/1000)

```text
En "Cafe Tiles: Cafetería Acogedora", despeja la mesa, la bandeja y el estante para superar el nivel.

1. Las fichas se apilan en capas. Solo puedes tomar una si ninguna de arriba la tapa.
2. La ficha va a la bandeja de 7 espacios: junta tres platos iguales para eliminarlos. Si un cliente pidió ese plato, el trío va a él y paga el doble más propina; si no, pasa a la vitrina y también da monedas.
3. En el mostrador esperan hasta tres clientes. Atiende sus pedidos para ganar monedas y estrellas: tres estrellas si casi todos los tríos van a clientes.
4. Los platos bajo campanas se descubren cuando su ficha se libera. Las fichas doradas en un trío dan monedas extra.
5. Encadena tríos para mantener el combo y ganar monedas extra.

Si la bandeja se llena con 7 fichas sin trío, la cocina se atasca. El chef mueve tres fichas al estante; tócalas para devolverlas. Cuando lo necesites, usa Deshacer, Mezclar y Pedido rápido. Ganar un nivel da monedas y estrellas para decorar tu café.
```

---

## Português (pt)

### Название (34/50)

```text
Cafe Tiles: Cafeteria Aconchegante
```

### Короткое описание (67/70)

```text
Combine 3 peças de comida, atenda clientes fofos e decore seu café!
```

### Описание для SEO (138/160)

```text
Puzzle de combinar 3 peças em uma cafeteria aconchegante: junte comidas, atenda animais fofos e decore seu café no navegador. Jogue agora!
```

### Об игре (992/1000)

```text
Boas-vindas a "Cafe Tiles: Cafeteria Aconchegante": um puzzle de combinar peças sem pressa ou punições.

As mesas têm camadas de comidas gostosas: croissants, hambúrgueres, pizza, donuts, café e mais. Pegue apenas as peças livres de cima e junte três pratos iguais na bandeja para completar um pedido. Pedidos pagam o dobro de moedas e gorjeta; um trio sem pedido também rende moedas na vitrine.

Oito animais visitam o café: Gato, Urso, Coelho, Panda, Raposa, Sapo, Porquinho e Pinguim. Nunca ficam sem atendimento: a paciência só muda a gorjeta. Há 151 níveis com novos pratos, desafios, peças douradas, pratos sob campânulas e clientes VIP.

Decore o café com moedas: papel de parede, balcão, luzes, plantas, mesas, doces e flores. Cada melhoria aumenta a renda; tarefas do chef, combos, baú de estrelas, presentes por tempo de jogo e o álbum com corações e estrelas trazem metas e recompensas.

Jogue no navegador pelo computador ou celular, na vertical ou horizontal e sem instalar nada.
```

### Как играть (997/1000)

```text
"Cafe Tiles: Cafeteria Aconchegante": limpe a mesa, a bandeja e a prateleira para concluir o nível.

1. As peças ficam em camadas na mesa. Só pode pegar uma se nenhuma de cima a estiver cobrindo.
2. A peça vai para a bandeja de 7 espaços. Junte três pratos iguais e eles somem. Se um cliente pediu esse prato, o trio vai para ele e paga o dobro de moedas mais gorjeta. Se ninguém pediu, vai para a vitrine e também rende moedas.
3. Até três clientes esperam no balcão. Complete os pedidos para ganhar moedas e estrelas: três estrelas quando quase todos os trios vão para clientes.
4. Pratos sob campânulas são revelados quando a peça fica livre. Peças douradas em um trio dão moedas extras.
5. Encadeie trios para manter o combo e ganhar moedas extras.

Se a bandeja encher com 7 peças sem trio, a cozinha trava. O chef move três peças para a prateleira; toque nelas para devolvê-las. Quando precisar, use Desfazer, Embaralhar e Pedido rápido. Vencer rende moedas e estrelas para decorar seu café.
```
