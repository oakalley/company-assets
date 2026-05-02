const QUESTIONS = [

  // ─── GEOGRAPHY – Difficulty 1 ───────────────────────────────────────────
  {
    id: 1, category: "geography", difficulty: 1, type: "multiple",
    question: "What is the capital city of France?",
    options: ["Lyon", "Paris", "Marseille", "Bordeaux"],
    correct: "Paris",
    fact: "Paris has been France's capital since 987 AD and is one of the world's most visited cities, welcoming over 30 million tourists each year."
  },
  {
    id: 2, category: "geography", difficulty: 1, type: "multiple",
    question: "Which country does the Colosseum belong to?",
    options: ["Greece", "Spain", "Italy", "Portugal"],
    correct: "Italy",
    fact: "The Colosseum in Rome was completed in 80 AD and could hold between 50,000–80,000 spectators for gladiatorial contests and public spectacles."
  },
  {
    id: 3, category: "geography", difficulty: 1, type: "truefalse",
    question: "The Sahara Desert extends into southern Spain.",
    correct: "False",
    fact: "The Sahara Desert is entirely in Africa. Spain's southernmost point is about 14 km from Morocco, but the desert does not cross into Europe."
  },
  {
    id: 4, category: "geography", difficulty: 1, type: "multiple",
    question: "What is the longest river in Europe?",
    options: ["Danube", "Rhine", "Volga", "Thames"],
    correct: "Volga",
    fact: "The Volga River stretches 3,530 km across Russia, draining into the Caspian Sea. It is central to Russian culture and is often called 'Mother Volga'."
  },
  {
    id: 5, category: "geography", difficulty: 1, type: "multiple",
    question: "Which mountain range forms a natural border between France and Spain?",
    options: ["Alps", "Carpathians", "Apennines", "Pyrenees"],
    correct: "Pyrenees",
    fact: "The Pyrenees stretch 491 km from the Bay of Biscay to the Mediterranean Sea and reach a maximum height of 3,404 m at Aneto Peak in Spain."
  },
  {
    id: 6, category: "geography", difficulty: 1, type: "multiple",
    question: "What is the capital of Germany?",
    options: ["Munich", "Hamburg", "Frankfurt", "Berlin"],
    correct: "Berlin",
    fact: "Berlin became the unified capital of Germany in 1990 after reunification. It is the largest city in Germany with a population of about 3.7 million."
  },
  {
    id: 7, category: "geography", difficulty: 1, type: "truefalse",
    question: "The United Kingdom is made up of four countries: England, Scotland, Wales, and Northern Ireland.",
    correct: "True",
    fact: "Each of the four countries has its own patron saint: St George (England), St Andrew (Scotland), St David (Wales), and St Patrick (Northern Ireland)."
  },

  // ─── GEOGRAPHY – Difficulty 2 ───────────────────────────────────────────
  {
    id: 8, category: "geography", difficulty: 2, type: "multiple",
    question: "What is the smallest country in Europe by area?",
    options: ["Monaco", "San Marino", "Liechtenstein", "Vatican City"],
    correct: "Vatican City",
    fact: "Vatican City covers just 0.44 km² within Rome. It became an independent state in 1929 under the Lateran Treaty signed by Mussolini and the Holy See."
  },
  {
    id: 9, category: "geography", difficulty: 2, type: "truefalse",
    question: "Switzerland is a member of the European Union.",
    correct: "False",
    fact: "Switzerland rejected EU membership in a 1992 referendum. Instead, it maintains bilateral agreements with the EU and is a member of the Schengen Area."
  },
  {
    id: 10, category: "geography", difficulty: 2, type: "multiple",
    question: "Which sea lies between Italy and the Balkans?",
    options: ["Tyrrhenian Sea", "Adriatic Sea", "Ionian Sea", "Ligurian Sea"],
    correct: "Adriatic Sea",
    fact: "The Adriatic Sea is about 800 km long. Venice was built on 118 small islands in its northern lagoon, and the city is famously sinking at roughly 1–2 mm per year."
  },
  {
    id: 11, category: "geography", difficulty: 2, type: "multiple",
    question: "Which peninsula encompasses both Spain and Portugal?",
    options: ["Scandinavian Peninsula", "Balkan Peninsula", "Iberian Peninsula", "Jutland Peninsula"],
    correct: "Iberian Peninsula",
    fact: "The Iberian Peninsula covers 582,000 km² and also includes the small nation of Andorra and the British Overseas Territory of Gibraltar."
  },
  {
    id: 12, category: "geography", difficulty: 2, type: "multiple",
    question: "What is the capital of Portugal?",
    options: ["Porto", "Faro", "Lisbon", "Coimbra"],
    correct: "Lisbon",
    fact: "Lisbon is one of Europe's oldest capitals and the westernmost capital city in continental Europe. It was almost entirely rebuilt after a devastating earthquake in 1755."
  },
  {
    id: 13, category: "geography", difficulty: 2, type: "truefalse",
    question: "Norway shares a land border with Russia.",
    correct: "True",
    fact: "Norway and Russia share a 196 km border in the far north, near the town of Kirkenes in Norway. This makes Norway the only NATO member with a land border with Russia in western Europe."
  },

  // ─── GEOGRAPHY – Difficulty 3 ───────────────────────────────────────────
  {
    id: 14, category: "geography", difficulty: 3, type: "multiple",
    question: "Which European country has the most coastline?",
    options: ["Greece", "Norway", "Denmark", "United Kingdom"],
    correct: "Norway",
    fact: "Norway's coastline measures an extraordinary 83,281 km when fjords and islands are included — roughly twice the circumference of the Earth."
  },
  {
    id: 15, category: "geography", difficulty: 3, type: "multiple",
    question: "Which European capital city is traditionally said to have been built on seven hills?",
    options: ["Athens", "Madrid", "Lisbon", "Rome"],
    correct: "Rome",
    fact: "Rome's seven hills — Aventine, Caelian, Capitoline, Esquiline, Palatine, Quirinal, and Viminal — were central to ancient Roman religion, politics, and mythology."
  },
  {
    id: 16, category: "geography", difficulty: 3, type: "truefalse",
    question: "The Danube River flows through more countries than any other river in the world.",
    correct: "True",
    fact: "The Danube passes through or borders 10 countries: Germany, Austria, Slovakia, Hungary, Croatia, Serbia, Romania, Bulgaria, Moldova, and Ukraine — a world record."
  },
  {
    id: 17, category: "geography", difficulty: 3, type: "multiple",
    question: "Which archipelago is an autonomous region of Portugal located near the African coast?",
    options: ["Canary Islands", "Balearic Islands", "Azores", "Faroe Islands"],
    correct: "Azores",
    fact: "The Azores sit 1,500 km west of Portugal in the Atlantic Ocean and are known for volcanic lakes, whale watching, and some of Europe's best surf."
  },
  {
    id: 18, category: "geography", difficulty: 3, type: "multiple",
    question: "Which strait connects the Black Sea to the Sea of Marmara and separates Europe from Asia?",
    options: ["Strait of Gibraltar", "Strait of Messina", "Bosphorus Strait", "Strait of Dover"],
    correct: "Bosphorus Strait",
    fact: "The Bosphorus is only 700 m wide at its narrowest point. Istanbul, which straddles it, is the only city in the world to span two continents."
  },

  // ─── GEOGRAPHY – Difficulty 4 ───────────────────────────────────────────
  {
    id: 19, category: "geography", difficulty: 4, type: "multiple",
    question: "Which European country has the greatest number of recognized islands?",
    options: ["Greece", "Finland", "Norway", "Sweden"],
    correct: "Sweden",
    fact: "Sweden has approximately 221,800 islands, though only around 1,000 are inhabited year-round. Finland comes second with about 179,000 islands."
  },
  {
    id: 20, category: "geography", difficulty: 4, type: "truefalse",
    question: "Liechtenstein is one of only two doubly-landlocked countries in the world.",
    correct: "True",
    fact: "Liechtenstein and Uzbekistan are the world's only doubly-landlocked countries — entirely surrounded by landlocked nations. Liechtenstein is bordered by Switzerland and Austria."
  },
  {
    id: 21, category: "geography", difficulty: 4, type: "multiple",
    question: "What is the highest mountain in the Alps?",
    options: ["Matterhorn", "Mont Blanc", "Eiger", "Jungfrau"],
    correct: "Mont Blanc",
    fact: "Mont Blanc stands at 4,808 m on the French-Italian border and is the highest peak in both the Alps and Western Europe. It was first summited in 1786."
  },
  {
    id: 22, category: "geography", difficulty: 4, type: "multiple",
    question: "In which Scandinavian country is the city of Malmö located?",
    options: ["Denmark", "Norway", "Finland", "Sweden"],
    correct: "Sweden",
    fact: "Malmö is Sweden's third-largest city and is connected to Copenhagen, Denmark by the Øresund Bridge — a combined rail and road bridge opened in 2000."
  },

  // ─── GEOGRAPHY – Difficulty 5 ───────────────────────────────────────────
  {
    id: 23, category: "geography", difficulty: 5, type: "multiple",
    question: "Which European capital city sits at the highest elevation above sea level?",
    options: ["Bern", "Madrid", "Andorra la Vella", "Vaduz"],
    correct: "Andorra la Vella",
    fact: "Andorra la Vella sits at 1,023 m above sea level, making it the highest capital in Europe. It is also the capital of the co-principality of Andorra, jointly ruled by France and Spain."
  },
  {
    id: 24, category: "geography", difficulty: 5, type: "truefalse",
    question: "The island of Sardinia is geographically closer to Africa than to the Italian mainland.",
    correct: "False",
    fact: "Sardinia is about 200 km from mainland Italy and about 180 km from Tunisia in Africa. It is slightly closer to Africa but is an autonomous region of Italy."
  },
  {
    id: 25, category: "geography", difficulty: 5, type: "multiple",
    question: "Which European country is home to the Hallstatt region, considered the birthplace of the Celtic Iron Age culture?",
    options: ["Germany", "Czech Republic", "Austria", "Hungary"],
    correct: "Austria",
    fact: "Hallstatt in Austria gives its name to the Hallstatt culture (800–450 BC). Salt mining there dates back 7,000 years, making it one of the world's oldest salt mines still in operation."
  },

  // ─── CULTURE – Difficulty 1 ───────────────────────────────────────────
  {
    id: 26, category: "culture", difficulty: 1, type: "multiple",
    question: "Which famous artist painted the Mona Lisa?",
    options: ["Michelangelo", "Raphael", "Caravaggio", "Leonardo da Vinci"],
    correct: "Leonardo da Vinci",
    fact: "Da Vinci painted the Mona Lisa between 1503 and 1519. The painting is also known as La Gioconda and is displayed behind bulletproof glass at the Louvre in Paris."
  },
  {
    id: 27, category: "culture", difficulty: 1, type: "truefalse",
    question: "The Renaissance artistic and cultural movement began in Italy.",
    correct: "True",
    fact: "The Renaissance began in Florence, Italy in the 14th century, fuelled by wealthy patrons like the Medici family. It spread across Europe over the following 200 years."
  },
  {
    id: 28, category: "culture", difficulty: 1, type: "multiple",
    question: "Which country is famous for the flamenco dance style?",
    options: ["Italy", "Portugal", "Greece", "Spain"],
    correct: "Spain",
    fact: "Flamenco originated in Andalusia, southern Spain, with roots in Romani, Moorish, and Spanish folk traditions. UNESCO inscribed it on its Intangible Cultural Heritage list in 2010."
  },
  {
    id: 29, category: "culture", difficulty: 1, type: "multiple",
    question: "In which city is the Eiffel Tower located?",
    options: ["Brussels", "Paris", "Lyon", "Marseille"],
    correct: "Paris",
    fact: "Gustave Eiffel built the tower as the entrance arch for the 1889 World's Fair. Originally intended to be dismantled after 20 years, it is now the most-visited paid monument on Earth."
  },
  {
    id: 30, category: "culture", difficulty: 1, type: "multiple",
    question: "Where was the playwright William Shakespeare born?",
    options: ["London", "Oxford", "Stratford-upon-Avon", "Cambridge"],
    correct: "Stratford-upon-Avon",
    fact: "Shakespeare was born in Stratford-upon-Avon, Warwickshire in 1564. His birthplace is now a museum and attracts over half a million visitors per year."
  },

  // ─── CULTURE – Difficulty 2 ───────────────────────────────────────────
  {
    id: 31, category: "culture", difficulty: 2, type: "multiple",
    question: "Which ancient civilisation is credited with the origins of Western democracy?",
    options: ["Roman", "Egyptian", "Greek", "Phoenician"],
    correct: "Greek",
    fact: "Athens introduced demokratia ('rule by the people') around 508 BC under the statesman Cleisthenes. This direct democracy allowed male citizens to vote on laws in an assembly."
  },
  {
    id: 32, category: "culture", difficulty: 2, type: "truefalse",
    question: "The Louvre Museum in Paris was originally built as a royal fortress.",
    correct: "True",
    fact: "The Louvre was built as a fortress in 1190 by King Philip II to defend Paris. It became a royal palace under Francis I in the 16th century before being converted into a museum in 1793."
  },
  {
    id: 33, category: "culture", difficulty: 2, type: "multiple",
    question: "Which city is home to the famous Prado Museum?",
    options: ["Barcelona", "Seville", "Madrid", "Valencia"],
    correct: "Madrid",
    fact: "The Prado, opened in 1819, holds one of the world's finest collections of European art, including major works by Velázquez, Goya, El Greco, and Hieronymus Bosch."
  },
  {
    id: 34, category: "culture", difficulty: 2, type: "multiple",
    question: "Which Russian city is home to the Hermitage Museum?",
    options: ["Moscow", "St. Petersburg", "Kazan", "Novosibirsk"],
    correct: "St. Petersburg",
    fact: "The Hermitage, founded in 1764 by Catherine the Great, is one of the world's largest museums. Its collection spans 3 million items displayed across six historic buildings including the Winter Palace."
  },
  {
    id: 35, category: "culture", difficulty: 2, type: "truefalse",
    question: "The Nobel Prize was established by Alfred Nobel, a Swedish inventor and chemist.",
    correct: "True",
    fact: "Alfred Nobel, inventor of dynamite, established the prizes in his will in 1895. The Nobel Peace Prize is awarded in Oslo, while all others are given in Stockholm."
  },

  // ─── CULTURE – Difficulty 3 ───────────────────────────────────────────
  {
    id: 36, category: "culture", difficulty: 3, type: "multiple",
    question: "Who painted the ceiling of the Sistine Chapel?",
    options: ["Leonardo da Vinci", "Raphael", "Botticelli", "Michelangelo"],
    correct: "Michelangelo",
    fact: "Michelangelo painted the Sistine Chapel ceiling between 1508 and 1512 for Pope Julius II. He worked lying on his back on scaffolding and the project covered over 500 square metres."
  },
  {
    id: 37, category: "culture", difficulty: 3, type: "multiple",
    question: "Which city hosts the world's oldest international film festival?",
    options: ["Cannes", "Berlin", "Venice", "Rome"],
    correct: "Venice",
    fact: "The Venice Film Festival was founded in 1932, making it the world's oldest. Its top prize is the Golden Lion. The Cannes Film Festival, often considered more prestigious, launched in 1946."
  },
  {
    id: 38, category: "culture", difficulty: 3, type: "truefalse",
    question: "The traditional Venetian carnival, Carnevale di Venezia, was banned for nearly 200 years.",
    correct: "True",
    fact: "Venice Carnival was suppressed in 1797 when Napoleon conquered the Republic of Venice. It was only revived in 1979 as a cultural and tourist event. Today it draws over 3 million visitors."
  },
  {
    id: 39, category: "culture", difficulty: 3, type: "multiple",
    question: "Which famous unfinished basilica in Barcelona was designed by Antoni Gaudí?",
    options: ["Casa Batlló", "Sagrada Família", "Palau Güell", "Casa Milà"],
    correct: "Sagrada Família",
    fact: "Construction of the Sagrada Família began in 1882 and is still ongoing. Gaudí spent the last 43 years of his life on the project. It is expected to be completed around 2026."
  },
  {
    id: 40, category: "culture", difficulty: 3, type: "multiple",
    question: "Which European country is credited with inventing the art form of opera?",
    options: ["Germany", "France", "Austria", "Italy"],
    correct: "Italy",
    fact: "Opera was born in Florence, Italy around 1600 among a group of humanists known as the Camerata. The earliest surviving opera is Jacopo Peri's Euridice (1600)."
  },

  // ─── CULTURE – Difficulty 4 ───────────────────────────────────────────
  {
    id: 41, category: "culture", difficulty: 4, type: "multiple",
    question: "Which European country invented the printing press with movable type?",
    options: ["France", "England", "Netherlands", "Germany"],
    correct: "Germany",
    fact: "Johannes Gutenberg invented the printing press in Mainz, Germany around 1440. His Gutenberg Bible (1455) was the first major book printed in Europe with movable metal type."
  },
  {
    id: 42, category: "culture", difficulty: 4, type: "truefalse",
    question: "The ancient Greek epic poem the Iliad is attributed to the poet Homer.",
    correct: "True",
    fact: "Homer's Iliad (composed around 750 BC) tells the story of the Trojan War. It is considered one of the greatest works of Western literature and influenced Roman, Renaissance, and modern culture."
  },
  {
    id: 43, category: "culture", difficulty: 4, type: "multiple",
    question: "The Bayreuth Festival in Germany is dedicated to the operas of which composer?",
    options: ["Beethoven", "Mozart", "Bach", "Richard Wagner"],
    correct: "Richard Wagner",
    fact: "The Bayreuth Festival has been held annually since 1876 in a theatre Wagner specifically designed. Tickets are famously difficult to obtain — the waiting list can exceed ten years."
  },
  {
    id: 44, category: "culture", difficulty: 4, type: "multiple",
    question: "What is the name of the medieval French epic poem celebrating the deeds of Charlemagne's knights?",
    options: ["Le Morte d'Arthur", "Beowulf", "The Song of Roland", "The Divine Comedy"],
    correct: "The Song of Roland",
    fact: "La Chanson de Roland, written around 1040–1115 AD, is the oldest surviving major work of French literature. It depicts the Battle of Roncevaux Pass and Roland's heroic death in 778 AD."
  },

  // ─── CULTURE – Difficulty 5 ───────────────────────────────────────────
  {
    id: 45, category: "culture", difficulty: 5, type: "multiple",
    question: "The Elgin Marbles, currently held in the British Museum, originally decorated which ancient structure?",
    options: ["Temple of Zeus at Olympia", "Temple of Artemis at Ephesus", "Parthenon in Athens", "Colosseum in Rome"],
    correct: "Parthenon in Athens",
    fact: "Lord Elgin removed the marble sculptures from the Parthenon between 1801 and 1812. Greece has repeatedly requested their return, a debate that intensified ahead of the 2004 Athens Olympics."
  },
  {
    id: 46, category: "culture", difficulty: 5, type: "truefalse",
    question: "Dante Alighieri wrote The Divine Comedy in Latin, the scholarly language of medieval Europe.",
    correct: "False",
    fact: "Dante deliberately wrote The Divine Comedy (1308–1321) in the Tuscan Italian vernacular, not Latin. This choice helped establish Tuscan as the basis of the modern Italian language."
  },
  {
    id: 47, category: "culture", difficulty: 5, type: "multiple",
    question: "Which ancient European culture is considered to have introduced the first known alphabet to Europe?",
    options: ["Greeks", "Romans", "Etruscans", "Phoenicians via Greeks"],
    correct: "Phoenicians via Greeks",
    fact: "The Phoenicians developed the first widely-used alphabet around 1050 BC. The Greeks adapted it around 800 BC, adding vowels — a critical innovation — before passing it to the Romans."
  },

  // ─── FASHION – Difficulty 1 ───────────────────────────────────────────
  {
    id: 48, category: "fashion", difficulty: 1, type: "multiple",
    question: "Which city is globally recognised as the fashion capital of the world?",
    options: ["London", "New York", "Milan", "Paris"],
    correct: "Paris",
    fact: "Paris has been the centre of high fashion since the 17th century when Louis XIV made Versailles a stage for opulence. The city hosts the most prestigious Haute Couture shows twice a year."
  },
  {
    id: 49, category: "fashion", difficulty: 1, type: "truefalse",
    question: "Gucci is a French fashion brand.",
    correct: "False",
    fact: "Gucci was founded in Florence, Italy in 1921 by Guccio Gucci, who was inspired by the fine luggage he observed while working as a lift boy at the Savoy Hotel in London."
  },
  {
    id: 50, category: "fashion", difficulty: 1, type: "multiple",
    question: "Which country is the fashion house Chanel from?",
    options: ["Italy", "France", "Spain", "Belgium"],
    correct: "France",
    fact: "Gabrielle 'Coco' Chanel founded her fashion house in Paris in 1910. She revolutionised women's fashion by replacing restrictive corsets with comfortable yet elegant designs."
  },
  {
    id: 51, category: "fashion", difficulty: 1, type: "multiple",
    question: "What are the traditional wooden shoes worn in the Netherlands called?",
    options: ["Sabots", "Sandals", "Klompen", "Moccasins"],
    correct: "Klompen",
    fact: "Dutch klompen (clogs) have been worn since the 13th century, primarily by farmers and fishermen. Around 3 million pairs are still produced annually, mostly for tourists and collectors."
  },

  // ─── FASHION – Difficulty 2 ───────────────────────────────────────────
  {
    id: 52, category: "fashion", difficulty: 2, type: "multiple",
    question: "Which fashion designer founded the house of Dior?",
    options: ["Hubert de Givenchy", "Yves Saint Laurent", "Christian Dior", "Pierre Cardin"],
    correct: "Christian Dior",
    fact: "Christian Dior launched his fashion house in Paris in 1946. His debut 1947 'New Look' collection — featuring nipped waists and full skirts — caused a sensation and defined post-war femininity."
  },
  {
    id: 53, category: "fashion", difficulty: 2, type: "truefalse",
    question: "The fashion brand Burberry was founded in England.",
    correct: "True",
    fact: "Thomas Burberry opened his draper's shop in Basingstoke, Hampshire in 1856. He invented gabardine fabric in 1879 and Burberry trench coats were worn by British officers in WWI."
  },
  {
    id: 54, category: "fashion", difficulty: 2, type: "multiple",
    question: "Which Italian fashion house is famous for its iconic interlocking 'GG' logo and horse-bit loafer?",
    options: ["Prada", "Versace", "Fendi", "Gucci"],
    correct: "Gucci",
    fact: "The Gucci horse-bit loafer debuted in 1953 and remains one of fashion's most iconic shoes. The 'GG' monogram was introduced in the 1960s as a tribute to founder Guccio Gucci."
  },
  {
    id: 55, category: "fashion", difficulty: 2, type: "multiple",
    question: "Which European country is famous for producing Harris Tweed fabric?",
    options: ["Ireland", "England", "Wales", "Scotland"],
    correct: "Scotland",
    fact: "Harris Tweed is a handwoven fabric produced exclusively in the Outer Hebrides of Scotland. It is the only textile protected by its own Act of Parliament — the Harris Tweed Act of 1993."
  },
  {
    id: 56, category: "fashion", difficulty: 2, type: "truefalse",
    question: "Versace is a Spanish fashion brand.",
    correct: "False",
    fact: "Gianni Versace founded his fashion house in Milan, Italy in 1978. The brand is known for bold prints, bright colours, and its iconic Medusa logo. Gianni was tragically murdered in 1997."
  },

  // ─── FASHION – Difficulty 3 ───────────────────────────────────────────
  {
    id: 57, category: "fashion", difficulty: 3, type: "multiple",
    question: "Who was the creative director of Chanel for over 36 years, nicknamed the 'Kaiser of Fashion'?",
    options: ["Raf Simons", "Karl Lagerfeld", "John Galliano", "Alexander McQueen"],
    correct: "Karl Lagerfeld",
    fact: "Karl Lagerfeld joined Chanel in 1983 and transformed the brand into a global luxury powerhouse while simultaneously designing for Fendi and his own label until his death in 2019."
  },
  {
    id: 58, category: "fashion", difficulty: 3, type: "multiple",
    question: "In which year did Coco Chanel introduce the iconic 'little black dress'?",
    options: ["1915", "1920", "1926", "1932"],
    correct: "1926",
    fact: "Chanel's 1926 design was published in American Vogue, which called it 'Chanel's Ford' — predicting it would become a universal fashion staple, just as the Ford Model T was for cars."
  },
  {
    id: 59, category: "fashion", difficulty: 3, type: "truefalse",
    question: "Christian Louboutin's signature red soles were inspired by watching an assistant paint her nails.",
    correct: "True",
    fact: "In 1992, Louboutin was unhappy with a prototype shoe and grabbed his assistant's red nail polish to paint the sole. The look became his trademark and is now legally protected in many countries."
  },
  {
    id: 60, category: "fashion", difficulty: 3, type: "multiple",
    question: "Which traditional garment is famously worn by Scottish men at formal events and Highland games?",
    options: ["Toga", "Kilt", "Doublet", "Plaid"],
    correct: "Kilt",
    fact: "The modern kilt evolved from the 'great kilt' of 16th-century Highland Scotland. Each tartan pattern traditionally represents a specific Scottish clan, though standardised clan tartans are largely a 19th-century invention."
  },

  // ─── FASHION – Difficulty 4 ───────────────────────────────────────────
  {
    id: 61, category: "fashion", difficulty: 4, type: "multiple",
    question: "Which French fashion designer launched the groundbreaking 'Rive Gauche' ready-to-wear line in 1966, democratising high fashion?",
    options: ["Pierre Cardin", "Hubert de Givenchy", "André Courrèges", "Yves Saint Laurent"],
    correct: "Yves Saint Laurent",
    fact: "YSL's Rive Gauche boutique on the Rue de Tournon made designer fashion accessible to women who couldn't afford Haute Couture. The concept sparked a revolution in the fashion industry."
  },
  {
    id: 62, category: "fashion", difficulty: 4, type: "truefalse",
    question: "The fashion house Hermès was originally founded as a workshop making harnesses and bridles for horses.",
    correct: "True",
    fact: "Thierry Hermès founded the company in Paris in 1837 as a harness workshop serving European nobility. The horse-and-carriage logo reflects this heritage. The company only began making leather goods in the 1880s."
  },
  {
    id: 63, category: "fashion", difficulty: 4, type: "multiple",
    question: "What is the highest level of French dressmaking, characterised by made-to-measure garments using the finest fabrics?",
    options: ["Prêt-à-Porter", "Atelier Mode", "Haute Couture", "Bespoke"],
    correct: "Haute Couture",
    fact: "Haute Couture is regulated by the Chambre Syndicale de la Haute Couture. To qualify, a house must make clothes to order for private clients with multiple fittings and employ at least 20 staff."
  },

  // ─── FASHION – Difficulty 5 ───────────────────────────────────────────
  {
    id: 64, category: "fashion", difficulty: 5, type: "multiple",
    question: "Which Italian designer pioneered the concept of 'total look' fashion in the 1970s, insisting every detail of an outfit—from shoes to accessories—be considered together?",
    options: ["Giorgio Armani", "Gianni Versace", "Walter Albini", "Emilio Pucci"],
    correct: "Walter Albini",
    fact: "Walter Albini is often called the father of Italian Prêt-à-Porter. He was also the first Italian designer to show his collection on a catwalk in 1971, launching Italy's challenge to Paris's fashion dominance."
  },
  {
    id: 65, category: "fashion", difficulty: 5, type: "truefalse",
    question: "The Birkin bag by Hermès was named after French actress and singer Jane Birkin after a chance encounter on a flight.",
    correct: "True",
    fact: "In 1984, Jane Birkin sat next to Hermès CEO Jean-Louis Dumas on a flight and complained she couldn't find a good leather weekend bag. He sketched a design on an airline sick bag — the Birkin was born."
  },
  {
    id: 66, category: "fashion", difficulty: 5, type: "multiple",
    question: "Which Flemish city was the centre of the European textile trade in the 14th century and shaped fashion across the continent?",
    options: ["Bruges", "Ghent", "Antwerp", "Brussels"],
    correct: "Bruges",
    fact: "Medieval Bruges was the wealthiest city in northern Europe due to its cloth trade. Fine Flemish fabrics were exported across Europe, and Bruges merchants set fashion trends for royalty and nobility."
  },

  // ─── CUISINE – Difficulty 1 ───────────────────────────────────────────
  {
    id: 67, category: "cuisine", difficulty: 1, type: "multiple",
    question: "Which European country is credited with inventing pizza?",
    options: ["Greece", "Spain", "France", "Italy"],
    correct: "Italy",
    fact: "Modern pizza was created in Naples, Italy in the 18th–19th century. The classic Margherita pizza was supposedly created in 1889 to honour Queen Margherita of Savoy, featuring tomato, mozzarella, and basil."
  },
  {
    id: 68, category: "cuisine", difficulty: 1, type: "truefalse",
    question: "Croissants were invented in France.",
    correct: "False",
    fact: "The croissant originates from the Austrian kipferl. The crescent shape and flaky, layered dough were refined in Vienna. Viennese-style bakeries introduced them to Paris in the 1830s, where the French perfected the recipe."
  },
  {
    id: 69, category: "cuisine", difficulty: 1, type: "multiple",
    question: "Which country produces Champagne — the world's most famous sparkling wine?",
    options: ["Italy", "Spain", "Germany", "France"],
    correct: "France",
    fact: "Champagne can only legally be produced in the Champagne region of north-east France. The region's unique chalk soil and cool climate, combined with secondary fermentation in the bottle, create its signature bubbles."
  },
  {
    id: 70, category: "cuisine", difficulty: 1, type: "multiple",
    question: "What is the traditional Greek dip made from yogurt, cucumber, garlic, and olive oil?",
    options: ["Hummus", "Taramosalata", "Tzatziki", "Skordalia"],
    correct: "Tzatziki",
    fact: "Tzatziki is derived from the Turkish word 'cacık'. The dish is central to Greek mezze culture and is traditionally served as a dip, sauce, or condiment alongside grilled meats and pita bread."
  },
  {
    id: 71, category: "cuisine", difficulty: 1, type: "multiple",
    question: "Which country is the world's largest producer of olive oil?",
    options: ["Italy", "Greece", "Spain", "Portugal"],
    correct: "Spain",
    fact: "Spain produces around 45% of the world's olive oil, primarily from Andalusia. The country has over 300 million olive trees — more than any other nation. Jaén province alone produces more oil than Greece."
  },

  // ─── CUISINE – Difficulty 2 ───────────────────────────────────────────
  {
    id: 72, category: "cuisine", difficulty: 2, type: "multiple",
    question: "What is the name of the cold Spanish tomato soup traditionally served in summer?",
    options: ["Vichyssoise", "Borscht", "Gazpacho", "Soupe au pistou"],
    correct: "Gazpacho",
    fact: "Gazpacho originated in the Andalusian region of Spain. Before tomatoes arrived from the Americas, the original version was made with bread, garlic, and olive oil — a dish brought to Spain by the Moors."
  },
  {
    id: 73, category: "cuisine", difficulty: 2, type: "truefalse",
    question: "Gouda cheese originates from the Netherlands.",
    correct: "True",
    fact: "Gouda takes its name from the city of Gouda in South Holland, where it has been traded since the Middle Ages. The famous Gouda cheese market, held on Thursday mornings, still takes place today."
  },
  {
    id: 74, category: "cuisine", difficulty: 2, type: "multiple",
    question: "Which country is famous for its schnitzel — a thin, breaded meat cutlet?",
    options: ["Switzerland", "Hungary", "Germany", "Austria"],
    correct: "Austria",
    fact: "The Wiener Schnitzel (Viennese schnitzel) is Austria's national dish and must, by Austrian law, be made from veal. The dish is thought to have originated in Milan as 'cotoletta alla milanese'."
  },
  {
    id: 75, category: "cuisine", difficulty: 2, type: "multiple",
    question: "What is the delicate Portuguese egg custard tart, often dusted with cinnamon, called?",
    options: ["Madeleine", "Financier", "Pastel de nata", "Éclair"],
    correct: "Pastel de nata",
    fact: "Pastel de nata was created by monks at the Jerónimos Monastery in Lisbon before the 19th century. The original recipe remains a closely guarded secret. They are best eaten warm, straight from the oven."
  },
  {
    id: 76, category: "cuisine", difficulty: 2, type: "truefalse",
    question: "The Netherlands is the world's largest exporter of cheese.",
    correct: "True",
    fact: "The Netherlands exports around 650,000 tonnes of cheese annually — more than any other country. Major Dutch cheeses include Gouda, Edam, Maasdammer (Dutch Emmental), and Leerdammer."
  },

  // ─── CUISINE – Difficulty 3 ───────────────────────────────────────────
  {
    id: 77, category: "cuisine", difficulty: 3, type: "multiple",
    question: "Which European country introduced the thin waffle sandwich filled with caramel syrup called a stroopwafel?",
    options: ["Belgium", "Germany", "Netherlands", "Denmark"],
    correct: "Netherlands",
    fact: "The stroopwafel was invented in Gouda, Netherlands by baker Gerard Kamphuisen around 1810. They are traditionally placed on top of a hot cup of tea or coffee to warm and soften the caramel."
  },
  {
    id: 78, category: "cuisine", difficulty: 3, type: "truefalse",
    question: "Prosciutto di Parma can be legally produced anywhere in Italy, as long as it meets quality standards.",
    correct: "False",
    fact: "Prosciutto di Parma holds Protected Designation of Origin (PDO) status, meaning it can only be produced in the hills around Parma, Emilia-Romagna. The unique air of this specific area is considered essential to its curing."
  },
  {
    id: 79, category: "cuisine", difficulty: 3, type: "multiple",
    question: "What is the French culinary technique of slowly cooking food submerged in its own fat at a low temperature?",
    options: ["Sous-vide", "Confit", "Braise", "Poêlé"],
    correct: "Confit",
    fact: "Confit (from the French 'confire', to preserve) was originally a preservation method used in Gascony. Duck confit (confit de canard) remains one of the most iconic dishes of French regional cuisine."
  },
  {
    id: 80, category: "cuisine", difficulty: 3, type: "multiple",
    question: "Which European country consumes the most chocolate per capita?",
    options: ["Belgium", "Germany", "France", "Switzerland"],
    correct: "Switzerland",
    fact: "The Swiss consume around 10.3 kg of chocolate per person per year. Switzerland is also where milk chocolate was invented in 1875 by Daniel Peter, who used condensed milk developed by Henri Nestlé."
  },
  {
    id: 81, category: "cuisine", difficulty: 3, type: "multiple",
    question: "Which Scottish dish, made from sheep's offal mixed with oatmeal and onion cooked in a stomach casing, is the country's national dish?",
    options: ["Cullen skink", "Cock-a-leekie", "Clootie dumpling", "Haggis"],
    correct: "Haggis",
    fact: "Haggis is celebrated every year on Burns Night (25 January) in honour of poet Robert Burns. Burns wrote 'Address to a Haggis' in 1787, elevating it from peasant food to a point of national pride."
  },

  // ─── CUISINE – Difficulty 4 ───────────────────────────────────────────
  {
    id: 82, category: "cuisine", difficulty: 4, type: "multiple",
    question: "What is the Italian cheese-making technique — used for mozzarella and provolone — of heating and stretching the curd called?",
    options: ["Affinage", "Pasta filata", "Ricotta process", "Brine washing"],
    correct: "Pasta filata",
    fact: "Pasta filata ('spun paste') involves heating fresh cheese curd and then kneading and stretching it until smooth. Mozzarella di Bufala Campana, the most prized variety, is made from water buffalo milk in Campania."
  },
  {
    id: 83, category: "cuisine", difficulty: 4, type: "truefalse",
    question: "Saffron, used in paella and other Spanish dishes, was introduced to Spain by the Moors.",
    correct: "True",
    fact: "Arab traders brought saffron cultivation to the Iberian Peninsula around the 10th century. Spain is now the world's second-largest saffron producer after Iran. The spice is worth more than gold by weight."
  },
  {
    id: 84, category: "cuisine", difficulty: 4, type: "multiple",
    question: "Which French choux pastry dessert consists of a cream-filled cylindrical shell topped with chocolate icing?",
    options: ["Profiterole", "Paris-Brest", "Mille-feuille", "Éclair"],
    correct: "Éclair",
    fact: "The éclair was developed by French chef Marie-Antoine Carême in the early 19th century. Its name means 'flash of lightning' in French, possibly because it is eaten so quickly. The chocolate éclair remains France's most popular pastry."
  },
  {
    id: 85, category: "cuisine", difficulty: 4, type: "multiple",
    question: "Which Italian region is famous for producing Barolo, often called the 'King of Wines'?",
    options: ["Tuscany", "Sicily", "Veneto", "Piedmont"],
    correct: "Piedmont",
    fact: "Barolo is made from the Nebbiolo grape in the Langhe hills of Piedmont, north-west Italy. It must be aged a minimum of 3 years (5 for Riserva) and is renowned for its complex flavours of tar, roses, and dried fruit."
  },

  // ─── CUISINE – Difficulty 5 ───────────────────────────────────────────
  {
    id: 86, category: "cuisine", difficulty: 5, type: "multiple",
    question: "Which Catalan restaurant, credited with pioneering molecular gastronomy, was named 'Best Restaurant in the World' five times and closed in 2011?",
    options: ["Mugaritz", "Tickets", "elBulli", "Disfrutar"],
    correct: "elBulli",
    fact: "ElBulli in Roses, Catalonia was run by chef Ferran Adrià. It received 2 million reservation requests per year for 8,000 seats. Adrià's innovations — like olive oil spherification and hot gelées — changed global cooking."
  },
  {
    id: 87, category: "cuisine", difficulty: 5, type: "truefalse",
    question: "Sparkling wine made outside the Champagne region of France can legally be called 'Champagne' if it uses the same production method.",
    correct: "False",
    fact: "Under EU law and international treaties, only sparkling wine produced in the Champagne region using the méthode champenoise may be labelled 'Champagne'. Other regions must use different names: Cava (Spain), Prosecco (Italy), Crémant (other French regions)."
  },
  {
    id: 88, category: "cuisine", difficulty: 5, type: "multiple",
    question: "Which ancient Roman fish sauce, fermented from small fish and salt, was used across the Roman Empire as a universal condiment and flavour enhancer?",
    options: ["Muria", "Acetum", "Garum", "Defrutum"],
    correct: "Garum",
    fact: "Garum was to ancient Rome what soy sauce is to East Asia — ubiquitous and umami-rich. The best garum came from Spain. Modern fish sauces like Italian colatura di alici are its direct descendants."
  },

  // ─── BONUS QUESTIONS (mix of categories) ──────────────────────────────
  {
    id: 89, category: "geography", difficulty: 2, type: "multiple",
    question: "Which European capital is known as the 'City of Canals'?",
    options: ["Copenhagen", "Amsterdam", "Bruges", "Venice"],
    correct: "Venice",
    fact: "Venice is built on 118 small islands connected by 400+ bridges across 150+ canals. There are no roads — transport is entirely by boat. The city is sinking at about 1–2 mm per year due to groundwater extraction and natural subsidence."
  },
  {
    id: 90, category: "culture", difficulty: 2, type: "multiple",
    question: "Which annual music competition, first held in 1956, brings together European (and some non-European) countries to perform original songs?",
    options: ["Sanremo Festival", "Eurovision Song Contest", "Glastonbury Festival", "Eurosonic Noorderslag"],
    correct: "Eurovision Song Contest",
    fact: "Eurovision has been held every year since 1956 (except 2020 due to COVID). It is one of the world's longest-running and most-watched television programmes, attracting up to 200 million viewers annually."
  },
  {
    id: 91, category: "cuisine", difficulty: 2, type: "multiple",
    question: "What is the name of the rich, slow-cooked French beef stew braised in red wine, flavoured with vegetables and herbs?",
    options: ["Pot-au-feu", "Blanquette de veau", "Boeuf bourguignon", "Cassoulet"],
    correct: "Boeuf bourguignon",
    fact: "Boeuf bourguignon originates from Burgundy and was once peasant food made with cheaper cuts. Chef Julia Child's version in 'Mastering the Art of French Cooking' (1961) introduced it to American households."
  },
  {
    id: 92, category: "fashion", difficulty: 3, type: "multiple",
    question: "Which Italian city is considered the fashion capital of Italy, home to fashion houses like Prada, Armani, and Versace?",
    options: ["Rome", "Florence", "Naples", "Milan"],
    correct: "Milan",
    fact: "Milan became Italy's fashion capital after WWII when designers moved shows there from Florence. The city hosts one of the 'Big Four' fashion weeks alongside Paris, London, and New York."
  },
  {
    id: 93, category: "geography", difficulty: 3, type: "truefalse",
    question: "Iceland is geologically located on the boundary between the North American and Eurasian tectonic plates.",
    correct: "True",
    fact: "Iceland sits atop the Mid-Atlantic Ridge, where the North American and Eurasian plates are slowly pulling apart at about 2.5 cm per year. This makes Iceland one of the most volcanically active places on Earth."
  },
  {
    id: 94, category: "culture", difficulty: 3, type: "multiple",
    question: "Which European city hosted the first modern Olympic Games in 1896?",
    options: ["Paris", "London", "Rome", "Athens"],
    correct: "Athens",
    fact: "The 1896 Athens Games involved 241 athletes from 14 nations competing in 43 events. The Greek government had initially opposed the idea, but public enthusiasm — and a large donation from Greek businessman Georgios Averoff — made them possible."
  },
  {
    id: 95, category: "cuisine", difficulty: 3, type: "multiple",
    question: "What is the traditional Basque dish of small bite-sized snacks served on bread and held together with a toothpick?",
    options: ["Tapas", "Pintxos", "Raciones", "Tostas"],
    correct: "Pintxos",
    fact: "Pintxos (pronounced 'peen-chos') are the Basque Country's answer to tapas. San Sebastián, with more Michelin stars per capita than almost any city on Earth, is considered the world capital of pintxos culture."
  },
  {
    id: 96, category: "fashion", difficulty: 4, type: "multiple",
    question: "Which 18th-century French queen was so influential in fashion that she became known as the 'Minister of Fashion' and launched a global trend for towering powdered wigs?",
    options: ["Catherine de' Medici", "Marie Antoinette", "Madame de Pompadour", "Anne of Austria"],
    correct: "Marie Antoinette",
    fact: "Marie Antoinette's extravagant fashion choices — facilitated by her designer Rose Bertin — set trends across Europe. Her towering 'pouf' hairstyles, sometimes 90 cm high, incorporated ships, gardens, and even a model of a naval battle."
  },
  {
    id: 97, category: "geography", difficulty: 4, type: "multiple",
    question: "Which European microstate is governed by a Prince and sits within the French Riviera, being the world's second-smallest country?",
    options: ["San Marino", "Andorra", "Liechtenstein", "Monaco"],
    correct: "Monaco",
    fact: "Monaco covers just 2.02 km² and is the world's most densely populated sovereign state. Despite its tiny size, it has the world's highest GDP per capita and no income tax, attracting wealthy residents globally."
  },
  {
    id: 98, category: "culture", difficulty: 4, type: "multiple",
    question: "Which Irish literary tradition involved professional storytellers who preserved history, genealogy, and epic tales through oral performance?",
    options: ["Bards", "Druids", "Seanchaí", "Filidh"],
    correct: "Seanchaí",
    fact: "The seanchaí (Irish: 'bearer of old lore') tradition stretches back over 2,000 years. These professional storytellers were custodians of Irish history and mythology before widespread literacy. The tradition still survives in some rural Irish communities."
  },
  {
    id: 99, category: "cuisine", difficulty: 4, type: "truefalse",
    question: "Parmigiano-Reggiano cheese must be produced in a specific area of northern Italy and aged for a minimum of 12 months.",
    correct: "True",
    fact: "Parmigiano-Reggiano has been produced in the same way since at least the 13th century. It holds PDO status and can only be made in Parma, Reggio Emilia, Modena, and parts of Mantua and Bologna. A wheel weighs about 40 kg."
  },
  {
    id: 100, category: "fashion", difficulty: 5, type: "multiple",
    question: "The 'Balenciaga family tree' refers to the many renowned designers trained under Spanish couturier Cristóbal Balenciaga. Which future fashion legend was among his protégés?",
    options: ["Yves Saint Laurent", "Hubert de Givenchy", "Emanuel Ungaro", "All of the above"],
    correct: "All of the above",
    fact: "Balenciaga is considered the 'master of masters' in haute couture. Givenchy called him 'the only couturier in the truest sense'. His former staff include Givenchy, Ungaro, and Courrèges — collectively reshaping post-war fashion."
  },
  {
    id: 101, category: "geography", difficulty: 5, type: "multiple",
    question: "Which European exclave of Spain, located on the northern coast of Morocco, is a source of ongoing diplomatic tension with its neighbouring country?",
    options: ["Madeira", "Canary Islands", "Ceuta and Melilla", "Gibraltar"],
    correct: "Ceuta and Melilla",
    fact: "Ceuta and Melilla are two Spanish autonomous cities on the north African coast, enclosed by Morocco. Spain also holds sovereignty over Peñón de Vélez de la Gomera and several small islands, making it the only EU member with land borders in Africa."
  },
  {
    id: 102, category: "culture", difficulty: 5, type: "multiple",
    question: "The term 'Baroque' in art and architecture, which originated in 17th-century Europe, is believed to derive from a Portuguese word meaning what?",
    options: ["Grandeur", "Elaborate", "Imperfect pearl", "Golden light"],
    correct: "Imperfect pearl",
    fact: "The word 'baroque' likely comes from the Portuguese 'barroco', meaning an irregularly shaped pearl. The style originated in Rome around 1600 as the Catholic Church used dramatic art to counter the Protestant Reformation."
  },
  {
    id: 103, category: "cuisine", difficulty: 5, type: "multiple",
    question: "Which fermented Nordic dish — notorious for its pungent smell — is considered a delicacy in Sweden and involves herring fermented for months in barrels?",
    options: ["Gravlax", "Lutefisk", "Surströmming", "Rakfisk"],
    correct: "Surströmming",
    fact: "Surströmming (sour herring) is fermented for at least 6 months, producing enough gas to bulge its tin. Many airlines ban it as cargo due to its extreme smell. It is traditionally eaten in August at parties celebrating its release."
  },
  {
    id: 104, category: "geography", difficulty: 3, type: "multiple",
    question: "Which European country contains the Black Forest (Schwarzwald), a large forested mountain range?",
    options: ["Austria", "Switzerland", "Poland", "Germany"],
    correct: "Germany",
    fact: "The Black Forest in Baden-Württemberg, south-west Germany, covers about 6,000 km². It inspired many of the Brothers Grimm fairy tales, including Hansel and Gretel. It is also the birthplace of the cuckoo clock."
  },
  {
    id: 105, category: "culture", difficulty: 1, type: "multiple",
    question: "Which European country is the birthplace of the Brothers Grimm and their famous fairy tales?",
    options: ["Austria", "Denmark", "Netherlands", "Germany"],
    correct: "Germany",
    fact: "Jacob and Wilhelm Grimm published their famous collection 'Children's and Household Tales' in 1812. The stories — including Cinderella, Rapunzel, and Snow White — were collected from German oral traditions."
  },
  {
    id: 106, category: "fashion", difficulty: 2, type: "multiple",
    question: "Which Irish city is globally famous for producing fine linen, a fabric woven from flax that was central to the island's economy for centuries?",
    options: ["Cork", "Dublin", "Galway", "Belfast"],
    correct: "Belfast",
    fact: "Belfast was once known as 'Linenopolis' due to its dominance in global linen production during the 19th century. At its peak, Belfast produced more linen than anywhere else in the world."
  },
  {
    id: 107, category: "cuisine", difficulty: 1, type: "truefalse",
    question: "Belgium is famous for its waffles, chocolate, and is the birthplace of French fries.",
    correct: "True",
    fact: "Belgians contest the name 'French fries', claiming the dish originated in the Meuse valley of Belgium, where villagers fried fish — and, when rivers froze, potatoes — in winter. The confusion arose when American soldiers in WWI encountered Belgian frites."
  },
  {
    id: 108, category: "geography", difficulty: 2, type: "multiple",
    question: "Which geothermal hot spring and spa in Iceland has become one of the country's most visited tourist attractions?",
    options: ["Strokkur", "Geysir", "Mývatn Nature Baths", "Blue Lagoon"],
    correct: "Blue Lagoon",
    fact: "The Blue Lagoon's milky-blue water is rich in silica, algae, and minerals — a by-product of a nearby geothermal power plant. The water reaches temperatures of 37–40°C and is replenished every 48 hours."
  },
  {
    id: 109, category: "culture", difficulty: 2, type: "truefalse",
    question: "The Oktoberfest festival in Munich, Germany, is primarily a wine festival.",
    correct: "False",
    fact: "Oktoberfest is the world's largest beer festival, held annually in Munich. It started in 1810 to celebrate Crown Prince Ludwig's marriage. Over 6 million litres of beer are served each year in traditional Masskrüge (1-litre mugs)."
  },
  {
    id: 110, category: "cuisine", difficulty: 2, type: "multiple",
    question: "Which Italian city is the birthplace of tiramisu, the famous coffee-flavoured dessert?",
    options: ["Milan", "Naples", "Venice", "Treviso"],
    correct: "Treviso",
    fact: "Tiramisu ('pick me up' in Italian) was created at the restaurant Le Beccherie in Treviso, Veneto in the early 1960s. It combines savoiardi biscuits soaked in espresso, mascarpone cream, eggs, sugar, and cocoa powder."
  },
  {
    id: 111, category: "fashion", difficulty: 1, type: "multiple",
    question: "Which luxury French fashion house is famous for its interlocking 'C' logo and the iconic quilted handbag introduced in 1955?",
    options: ["Dior", "Hermès", "Chanel", "Louis Vuitton"],
    correct: "Chanel",
    fact: "The Chanel 2.55 bag, launched in February 1955, was revolutionary — it gave women a handbag with a shoulder strap so they could use both hands freely. The design has remained virtually unchanged for 70 years."
  },
  {
    id: 112, category: "geography", difficulty: 1, type: "multiple",
    question: "What is the capital of Norway?",
    options: ["Bergen", "Stavanger", "Oslo", "Trondheim"],
    correct: "Oslo",
    fact: "Oslo, founded in the 11th century, is one of Europe's fastest-growing cities. It consistently ranks among the world's most liveable cities and is home to the Nobel Peace Center and the Vigeland Sculpture Park."
  }
];
