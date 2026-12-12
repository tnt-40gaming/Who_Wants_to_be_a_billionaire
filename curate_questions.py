import json,random,collections,pathlib
ROOT=pathlib.Path(__file__).parent / "app/src/main/assets/game"
rng=random.Random(20261125)
pool=[]
def add(cat,level,q,a,b,c,d,source='',science=False,topic=''):
    row=[q,a,b,c,d]; assert len(set(x.casefold() for x in row[1:]))==4,row
    pool.append(dict(category=cat,level=level,row=row,source=source,science=science,topic=topic or cat))
def block(cat,level,raw,source='',science=False,topic=''):
    for line in raw.strip().splitlines():
        if not line.strip():continue
        add(cat,level,*[s.strip() for s in line.split('|')],source=source,science=science,topic=topic)
# Directly authored factual questions; comparable distractors, no first-letter hints.
block('GK',1,'''Which city is home to the Eiffel Tower?|Paris|Rome|London|Vienna
Which ocean lies between Africa and Australia?|Indian Ocean|Pacific Ocean|Atlantic Ocean|Arctic Ocean
Which country is famous for the Great Wall?|China|Japan|Vietnam|South Korea
What is the currency of Japan?|Yen|Won|Yuan|Baht
Which country is home to the city of Sydney?|Australia|New Zealand|Canada|United States
Which city is the capital of Italy?|Rome|Milan|Venice|Naples
Where is the Taj Mahal located?|Agra|Jaipur|Delhi|Lucknow
Which continent contains the Sahara Desert?|Africa|Asia|Australia|Europe
Which country has a maple leaf on its national flag?|Canada|Australia|Germany|Ireland
Which city is the capital of France?|Paris|Lyon|Marseille|Nice
Which country is home to the pyramids of Giza?|Egypt|Greece|Mexico|Iraq
Which country is the origin of the Olympic Games?|Greece|Italy|France|Spain
Which river flows through London?|Thames|Seine|Rhine|Danube
Which country is home to Mount Fuji?|Japan|China|Nepal|Indonesia
Which continent is Brazil in?|South America|North America|Africa|Europe
Which country is home to the city of Dubai?|United Arab Emirates|Qatar|Oman|Saudi Arabia
Which country has Lisbon as its capital?|Portugal|Spain|Italy|Greece
Which ocean lies west of California?|Pacific Ocean|Atlantic Ocean|Indian Ocean|Arctic Ocean
Which country is home to the city of Barcelona?|Spain|Portugal|Italy|France
Which city is the capital of Nepal?|Kathmandu|Pokhara|Thimphu|Dhaka''',topic='geography')
block('GK',1,'''In which sport is a shuttlecock used?|Badminton|Tennis|Squash|Table tennis
Which sport uses a bat, ball and wickets?|Cricket|Baseball|Hockey|Golf
Which sport has a position called goalkeeper?|Football|Tennis|Golf|Badminton
Which board game has a king and a queen?|Chess|Ludo|Scrabble|Carrom
Which sport is played at Wimbledon?|Tennis|Cricket|Golf|Rugby
Which sport is associated with the NBA?|Basketball|Baseball|Football|Ice hockey
Which sport uses a puck on ice?|Ice hockey|Curling|Figure skating|Ski jumping
In which sport is the term hole-in-one used?|Golf|Cricket|Tennis|Basketball
Which sport is Lionel Messi best known for?|Football|Basketball|Tennis|Cricket
Which sport is P. V. Sindhu known for?|Badminton|Tennis|Boxing|Archery
Which sport has a competition called the Ashes?|Cricket|Rugby|Football|Golf
Which sport is played on a table using small paddles and a light ball?|Table tennis|Snooker|Carrom|Squash''',topic='sports')
block('GK',1,'''Which instrument normally has black and white keys?|Piano|Violin|Trumpet|Flute
Which festival is widely known as the festival of lights in India?|Diwali|Holi|Onam|Pongal
Which festival in India is associated with throwing coloured powders?|Holi|Diwali|Baisakhi|Navratri
Which food is traditionally associated with Italy?|Pizza|Sushi|Kimchi|Tacos
Which country is sushi traditionally associated with?|Japan|Thailand|India|Greece
Who wrote the Indian national anthem?|Rabindranath Tagore|Bankim Chandra Chatterjee|Sarojini Naidu|Subramania Bharati
Which fictional detective lives at 221B Baker Street?|Sherlock Holmes|Hercule Poirot|Nancy Drew|Miss Marple
In which fairy tale does a glass slipper play a key role?|Cinderella|Rapunzel|Snow White|Sleeping Beauty
Which animated character is known for his round ears and white gloves?|Mickey Mouse|Donald Duck|Goofy|Pluto
Which musical instrument is played by blowing across a mouthpiece and has keys or holes?|Flute|Violin|Harp|Tabla
Which traditional dish is made by steaming fermented rice-and-lentil batter in small moulds?|Idli|Dosa|Puri|Paratha
Which language is most closely associated with the script called Hangul?|Korean|Thai|Japanese|Greek''',topic='culture')
block('GK',1,'''Who was the first person to set foot on the Moon?|Neil Armstrong|Buzz Aldrin|Yuri Gagarin|Michael Collins
Who is known as the Father of the Nation in India?|Mahatma Gandhi|Jawaharlal Nehru|Subhas Chandra Bose|Bhagat Singh
Which country gifted the Statue of Liberty to the United States?|France|Italy|Spain|Germany
Which ancient civilisation built the Colosseum?|Romans|Vikings|Mayans|Persians
Who was the first Prime Minister of independent India?|Jawaharlal Nehru|Sardar Patel|Rajendra Prasad|Lal Bahadur Shastri
Which month is India's Republic Day celebrated in?|January|August|October|November
Which international organisation uses the abbreviation UN?|United Nations|Universal Network|United Neighbours|Union of Nations
What is the main purpose of a library?|Providing access to books and information|Issuing passports|Selling railway tickets|Exchanging currency''',topic='history')
block('GK',2,'''Which country is home to the ancient city of Petra?|Jordan|Egypt|Turkey|Greece
Which river flows through Paris?|Seine|Thames|Rhine|Tiber
Which city is the capital of New Zealand?|Wellington|Auckland|Christchurch|Hamilton
Which country is home to the region of Tuscany?|Italy|France|Portugal|Spain
Which country has the city of Marrakech?|Morocco|Egypt|Tunisia|Jordan
Which city is the capital of Canada?|Ottawa|Toronto|Vancouver|Montreal
Which country is home to the ancient site Machu Picchu?|Peru|Chile|Mexico|Colombia
Which city is the capital of Australia?|Canberra|Sydney|Melbourne|Perth
Which country contains the city of Krakow?|Poland|Germany|Austria|Hungary
Which country shares the island of Hispaniola with Haiti?|Dominican Republic|Cuba|Jamaica|Barbados
Which river flows through Rome?|Tiber|Seine|Po|Rhine
Which country has the cities of Porto and Faro?|Portugal|Spain|France|Italy
Which sea lies between Italy and the Balkan Peninsula?|Adriatic Sea|Baltic Sea|Black Sea|Red Sea
Which city is the capital of Türkiye?|Ankara|Istanbul|Izmir|Antalya
Which country is home to the temple complex of Angkor Wat?|Cambodia|Thailand|Vietnam|Laos''',topic='geography')
block('GK',2,'''Who wrote The Jungle Book?|Rudyard Kipling|Roald Dahl|Lewis Carroll|Mark Twain
Who painted the Mona Lisa?|Leonardo da Vinci|Michelangelo|Raphael|Rembrandt
Who wrote Charlie and the Chocolate Factory?|Roald Dahl|Rudyard Kipling|J. M. Barrie|C. S. Lewis
Who composed the ballet Swan Lake?|Pyotr Tchaikovsky|Mozart|Beethoven|Chopin
Which Indian classical dance originated in Kerala?|Kathakali|Bharatanatyam|Odissi|Kuchipudi
Which instrument is associated with Ravi Shankar?|Sitar|Tabla|Sarod|Shehnai
Which country is associated with the dance flamenco?|Spain|Portugal|Italy|Greece
Which composer wrote The Four Seasons concertos?|Antonio Vivaldi|Johann Sebastian Bach|Franz Schubert|Joseph Haydn
Who wrote Alice's Adventures in Wonderland?|Lewis Carroll|J. M. Barrie|Beatrix Potter|Robert Louis Stevenson
Which author created the detective Hercule Poirot?|Agatha Christie|Arthur Conan Doyle|Enid Blyton|Dorothy L. Sayers
Which Indian state is famous for the Hornbill Festival?|Nagaland|Sikkim|Goa|Punjab
Which language was the epic Ramayana traditionally composed in?|Sanskrit|Tamil|Pali|Persian
Which artist painted The Starry Night?|Vincent van Gogh|Claude Monet|Paul Cézanne|Pablo Picasso
Which fictional sailor encounters a giant named Polyphemus in the Odyssey?|Odysseus|Achilles|Hector|Perseus
What is origami?|Paper folding|Wood carving|Glass blowing|Pottery glazing''',topic='culture')
block('GK',2,'''Which country won the first FIFA men's World Cup in 1930?|Uruguay|Brazil|Argentina|Italy
Which country hosted the 2016 Summer Olympics?|Brazil|China|Japan|Greece
What is the term for a score of zero in tennis?|Love|Nil|Duck|Blank
Which sport has a competition called the Ryder Cup?|Golf|Tennis|Cricket|Rugby
Which martial art originated in Japan and became an Olympic sport in 1964?|Judo|Taekwondo|Muay Thai|Kung fu
Which country is the traditional home of sumo wrestling?|Japan|China|Mongolia|South Korea
What is the maximum number of players from one team on a basketball court during normal play?|Five|Six|Seven|Nine
Which sport is associated with the Tour de France?|Cycling|Motor racing|Athletics|Sailing
Which chess piece moves diagonally only?|Bishop|Rook|Knight|King
Which football club plays its home games at Anfield?|Liverpool|Arsenal|Chelsea|Everton
Which sport uses the terms birdie and eagle for scores?|Golf|Tennis|Cricket|Baseball
Which sport is associated with the Ranji Trophy?|Cricket|Football|Hockey|Badminton''',topic='sports')
block('GK',2,'''Which empire built the Taj Mahal?|Mughal Empire|Maurya Empire|Gupta Empire|Maratha Empire
Which civilisation is credited with constructing Machu Picchu?|Inca|Aztec|Maya|Olmec
Who was the first woman Prime Minister of India?|Indira Gandhi|Sarojini Naidu|Pratibha Patil|Vijaya Lakshmi Pandit
Which document begins with the words We the People of India?|Constitution of India|Indian Penal Code|National Anthem|National Song
Which city was the first capital of the United States under its Constitution?|New York City|Washington DC|Boston|Philadelphia
Which leader is associated with the Salt March of 1930?|Mahatma Gandhi|Subhas Chandra Bose|Bal Gangadhar Tilak|Rajendra Prasad
Which civilisation developed along the Nile?|Ancient Egyptians|Ancient Romans|Ancient Greeks|Inca
Which country was formerly known as Siam?|Thailand|Myanmar|Cambodia|Laos
What is the name of India's lower house of Parliament?|Lok Sabha|Rajya Sabha|Vidhan Parishad|Supreme Court
Which international body has its main headquarters in New York City?|United Nations|World Health Organization|UNESCO|International Olympic Committee
Which historic city was buried by the eruption of Mount Vesuvius in AD 79?|Pompeii|Athens|Sparta|Carthage
Who was the first President of India?|Rajendra Prasad|S. Radhakrishnan|Jawaharlal Nehru|Zakir Husain''',topic='history')
block('GK',3,'''Which country is home to the city of Dubrovnik?|Croatia|Slovenia|Montenegro|Albania
Which strait separates Spain from Morocco?|Strait of Gibraltar|Bosporus|Strait of Hormuz|Dardanelles
Which country contains Lake Bled?|Slovenia|Croatia|Austria|Slovakia
Which river runs through Budapest?|Danube|Rhine|Elbe|Vistula
Which capital city stands on the River Liffey?|Dublin|Edinburgh|Cardiff|Belfast
Which mountain range forms a natural boundary between France and Spain?|Pyrenees|Alps|Carpathians|Apennines
Which country is home to the city of Samarkand?|Uzbekistan|Kazakhstan|Kyrgyzstan|Tajikistan
Which country is home to the ancient city of Bagan?|Myanmar|Thailand|Cambodia|Laos
Which island lies immediately south of mainland Australia?|Tasmania|Borneo|Sumatra|Java
Which African country contains the city of Timbuktu?|Mali|Niger|Senegal|Ghana
Which country is home to the city of Bergen?|Norway|Sweden|Finland|Denmark
Which country contains the city of Valparaíso?|Chile|Peru|Argentina|Uruguay
Which sea lies north of Turkey?|Black Sea|Caspian Sea|Red Sea|Baltic Sea
Which country contains the historic city of Fez?|Morocco|Algeria|Egypt|Tunisia''',topic='geography')
block('GK',3,'''Who wrote Pride and Prejudice?|Jane Austen|Charlotte Brontë|George Eliot|Virginia Woolf
Who wrote The Old Man and the Sea?|Ernest Hemingway|John Steinbeck|F. Scott Fitzgerald|Mark Twain
Who created the sculpture David housed in Florence's Accademia Gallery?|Michelangelo|Donatello|Bernini|Raphael
Which author wrote Gitanjali?|Rabindranath Tagore|R. K. Narayan|Munshi Premchand|Bankim Chandra Chatterjee
Which painter is closely associated with the Water Lilies series?|Claude Monet|Édouard Manet|Edgar Degas|Paul Gauguin
Who composed the opera The Magic Flute?|Wolfgang Amadeus Mozart|Ludwig van Beethoven|Giuseppe Verdi|Giacomo Puccini
Which dance form is traditionally associated with Assam?|Sattriya|Odissi|Kathak|Kuchipudi
Who wrote A Tale of Two Cities?|Charles Dickens|Thomas Hardy|George Orwell|Oscar Wilde
Which instrument is Bismillah Khan known for playing?|Shehnai|Sitar|Sarod|Santoor
Which country is the origin of the tango dance along with Uruguay?|Argentina|Brazil|Chile|Peru
Which Indian city hosts the annual classical music festival known as the December Music Season?|Chennai|Kolkata|Jaipur|Pune
Which author wrote The Guide?|R. K. Narayan|Mulk Raj Anand|Khushwant Singh|Ruskin Bond
Which composer was born in Salzburg in 1756?|Mozart|Beethoven|Bach|Haydn
Which artist created the painting Guernica?|Pablo Picasso|Salvador Dalí|Joan Miró|Diego Rivera''',topic='culture')
block('GK',3,'''Which trophy is awarded to the winner of the men's singles at Wimbledon?|Gentlemen's Singles Trophy|Davis Cup|Laver Cup|Ryder Cup
Which country hosted the first modern Olympic Games in 1896?|Greece|France|United Kingdom|Italy
Which Grand Slam tennis tournament is played on clay?|French Open|Australian Open|US Open|Wimbledon
Which country won the 1983 men's Cricket World Cup?|India|West Indies|Australia|England
Which athlete was known as the Flying Sikh?|Milkha Singh|P. T. Usha|Dhyan Chand|Abhinav Bindra
Which sport awards the Stanley Cup?|Ice hockey|Baseball|Basketball|American football
Which international tennis team competition is named after Dwight Davis?|Davis Cup|Laver Cup|Hopman Cup|United Cup
Which country hosted the 2010 FIFA men's World Cup?|South Africa|Brazil|Germany|Japan
Which country won the inaugural men's T20 Cricket World Cup in 2007?|India|Pakistan|Sri Lanka|Australia
Which sport is associated with the Thomas Cup?|Badminton|Tennis|Table tennis|Squash
Which country won the UEFA Euro 2016 men's football tournament?|Portugal|France|Germany|Spain
What is the term for a drawn chess game when the player to move has no legal move and is not in check?|Stalemate|Checkmate|Castling|Promotion''',topic='sports')
block('GK',3,'''Which ruler founded the Maurya Empire?|Chandragupta Maurya|Ashoka|Harsha|Samudragupta
Which treaty formally ended World War I between Germany and the Allied powers?|Treaty of Versailles|Treaty of Paris|Treaty of Rome|Treaty of Utrecht
Which city served as the capital of the Byzantine Empire?|Constantinople|Rome|Alexandria|Athens
Who led the first successful expedition to reach the South Pole?|Roald Amundsen|Robert Falcon Scott|Ernest Shackleton|James Cook
Which Indian leader gave the slogan Jai Jawan Jai Kisan?|Lal Bahadur Shastri|Jawaharlal Nehru|Sardar Patel|Indira Gandhi
Which year did the Berlin Wall fall?|1989|1985|1991|1993
Which empire was ruled by Suleiman the Magnificent?|Ottoman Empire|Roman Empire|Persian Empire|Mughal Empire
Which organisation was established in 1945 to promote international peace and cooperation?|United Nations|League of Nations|European Union|NATO
Which Indian ruler is associated with the Kalinga War?|Ashoka|Akbar|Harsha|Chandragupta II
Who was the first woman to serve as president of the UN General Assembly?|Vijaya Lakshmi Pandit|Eleanor Roosevelt|Indira Gandhi|Golda Meir
Which city hosted the first Asian Games in 1951?|New Delhi|Tokyo|Bangkok|Jakarta
Which agreement established the European Economic Community in 1957?|Treaty of Rome|Treaty of Maastricht|Treaty of Lisbon|Treaty of Versailles''',topic='history')
block('GK',4,'''Which country has the historic port city of Kotor?|Montenegro|Croatia|Albania|Slovenia
Which river forms much of the border between Romania and Bulgaria?|Danube|Dniester|Rhine|Volga
Which country is home to the city of Luang Prabang?|Laos|Cambodia|Vietnam|Thailand
Which country contains the ancient city of Carthage?|Tunisia|Egypt|Libya|Morocco
Which capital city lies near the confluence of the Blue and White Nile?|Khartoum|Cairo|Addis Ababa|Juba
Which country contains the region of Transylvania?|Romania|Hungary|Bulgaria|Serbia
Which strait connects the Black Sea to the Sea of Marmara?|Bosporus|Dardanelles|Gibraltar|Hormuz
Which country has the city of Mostar?|Bosnia and Herzegovina|Montenegro|Croatia|Serbia
Which country's mainland is separated from the island of Sicily by the Strait of Messina?|Italy|Greece|France|Spain
Which river flows through the city of Cologne?|Rhine|Elbe|Danube|Oder
Which country is home to the city of Gdańsk?|Poland|Germany|Lithuania|Estonia
Which country contains the city of Tabriz?|Iran|Iraq|Türkiye|Armenia''',topic='geography')
block('GK',4,'''Who wrote One Hundred Years of Solitude?|Gabriel García Márquez|Mario Vargas Llosa|Jorge Luis Borges|Pablo Neruda
Who wrote Things Fall Apart?|Chinua Achebe|Wole Soyinka|Ngũgĩ wa Thiong'o|Ben Okri
Which artist painted The Persistence of Memory?|Salvador Dalí|Pablo Picasso|René Magritte|Joan Miró
Who composed the opera La traviata?|Giuseppe Verdi|Giacomo Puccini|Gioachino Rossini|Gaetano Donizetti
Which author wrote Midnight's Children?|Salman Rushdie|V. S. Naipaul|Amitav Ghosh|Arundhati Roy
Which ancient Indian playwright wrote Abhijnanashakuntalam?|Kalidasa|Bhasa|Bhavabhuti|Vishakhadatta
Which Japanese author wrote The Tale of Genji?|Murasaki Shikibu|Sei Shōnagon|Yasunari Kawabata|Natsume Sōseki
Who painted The Birth of Venus?|Sandro Botticelli|Titian|Raphael|Caravaggio
Which instrument is associated with the musician Shivkumar Sharma?|Santoor|Sitar|Sarangi|Sarod
Which author wrote The Trial?|Franz Kafka|Thomas Mann|Hermann Hesse|Rainer Maria Rilke
Which composer wrote the symphonic poem Finlandia?|Jean Sibelius|Edvard Grieg|Antonín Dvořák|Bedřich Smetana
Which poet wrote the collection Leaves of Grass?|Walt Whitman|Robert Frost|Emily Dickinson|T. S. Eliot''',topic='culture')
block('GK',4,'''Which city hosted the 1992 Summer Olympics?|Barcelona|Seoul|Atlanta|Athens
Which country won the first Rugby World Cup in 1987?|New Zealand|Australia|England|France
Which country won the 1975 inaugural men's Cricket World Cup?|West Indies|Australia|England|Pakistan
Which footballer was nicknamed the Black Panther and played for Portugal?|Eusébio|Luís Figo|Cristiano Ronaldo|Rui Costa
Which country won the first women's FIFA World Cup in 1991?|United States|Norway|Germany|China
Which sport awards the Sudirman Cup?|Badminton|Table tennis|Squash|Volleyball
Which country hosted the 1964 Summer Olympics?|Japan|Mexico|Italy|Australia
Which chess champion was defeated by Deep Blue in a 1997 match?|Garry Kasparov|Anatoly Karpov|Bobby Fischer|Vladimir Kramnik
Which country hosted the 1998 FIFA men's World Cup?|France|Italy|United States|Germany
Which Indian athlete won the country's first individual Olympic gold medal?|Abhinav Bindra|Leander Paes|Rajyavardhan Singh Rathore|Sushil Kumar''',topic='sports')
block('GK',4,'''Who was the first emperor of a unified China?|Qin Shi Huang|Kublai Khan|Emperor Wu of Han|Sun Yat-sen
Which ruler commissioned the construction of Fatehpur Sikri?|Akbar|Shah Jahan|Jahangir|Humayun
Which country was the first to grant women the vote in national parliamentary elections in 1893?|New Zealand|Australia|Finland|Norway
Which city hosted the 1955 Asian-African Conference?|Bandung|Jakarta|Cairo|New Delhi
Which ancient civilisation used a writing system known as cuneiform?|Sumerians|Inca|Romans|Vikings
Which historical figure founded the city of Alexandria in Egypt?|Alexander the Great|Julius Caesar|Ptolemy I|Cleopatra VII
Which Indian leader founded the Servants of India Society?|Gopal Krishna Gokhale|Bal Gangadhar Tilak|Dadabhai Naoroji|Lala Lajpat Rai
Which dynasty ruled England when Elizabeth I was queen?|Tudor|Stuart|Plantagenet|Hanover
Which agreement signed in 1992 created the European Union?|Treaty of Maastricht|Treaty of Rome|Treaty of Nice|Treaty of Lisbon
Which explorer's expedition was the first to circumnavigate the globe?|Ferdinand Magellan|Christopher Columbus|Vasco da Gama|James Cook
Which city was the seat of the ancient Vijayanagara Empire?|Hampi|Badami|Thanjavur|Madurai
Who was the first Secretary-General of the United Nations?|Trygve Lie|Dag Hammarskjöld|U Thant|Kurt Waldheim''',topic='history')
block('GK',5,'''Which country is home to the ancient ruins of Palmyra?|Syria|Jordan|Lebanon|Iraq
Which river meets the Saône in Lyon?|Rhône|Loire|Seine|Garonne
Which strait separates the islands of Java and Sumatra?|Sunda Strait|Malacca Strait|Lombok Strait|Makassar Strait
Which country is home to the ancient city of Merv?|Turkmenistan|Uzbekistan|Iran|Kazakhstan
Which country contains the city of Ohrid?|North Macedonia|Albania|Bulgaria|Greece
Which sea separates the Arabian Peninsula from northeastern Africa?|Red Sea|Arabian Sea|Mediterranean Sea|Caspian Sea
Which capital city is located on the River Vltava?|Prague|Bratislava|Vienna|Warsaw
Which country is home to the ancient site of Persepolis?|Iran|Iraq|Türkiye|Afghanistan
Which country contains the historic city of Kairouan?|Tunisia|Morocco|Algeria|Egypt
Which river forms the famous Victoria Falls?|Zambezi|Congo|Nile|Limpopo''',topic='geography')
block('GK',5,'''Who wrote The Name of the Rose?|Umberto Eco|Italo Calvino|Gabriel García Márquez|José Saramago
Which artist painted The Night Watch?|Rembrandt|Johannes Vermeer|Peter Paul Rubens|Frans Hals
Who wrote the epic poem Paradise Lost?|John Milton|Geoffrey Chaucer|William Blake|John Donne
Which composer wrote the opera The Barber of Seville?|Gioachino Rossini|Giuseppe Verdi|Giacomo Puccini|Vincenzo Bellini
Who wrote The God of Small Things?|Arundhati Roy|Kiran Desai|Anita Desai|Jhumpa Lahiri
Which artist painted The Garden of Earthly Delights?|Hieronymus Bosch|Pieter Bruegel the Elder|Albrecht Dürer|Jan van Eyck
Who wrote the play Waiting for Godot?|Samuel Beckett|Harold Pinter|Eugène Ionesco|Bertolt Brecht
Which author wrote The Discovery of India?|Jawaharlal Nehru|Mahatma Gandhi|B. R. Ambedkar|Sardar Patel
Which composer wrote the ballet The Firebird?|Igor Stravinsky|Sergei Prokofiev|Dmitri Shostakovich|Pyotr Tchaikovsky
Which artist sculpted The Thinker?|Auguste Rodin|Camille Claudel|Constantin Brâncuși|Henry Moore
Which author wrote the novel Beloved?|Toni Morrison|Alice Walker|Maya Angelou|Zora Neale Hurston
Which poet wrote The Waste Land?|T. S. Eliot|Ezra Pound|W. B. Yeats|W. H. Auden''',topic='culture')
block('GK',5,'''Which city hosted the 1952 Summer Olympics?|Helsinki|Stockholm|Oslo|Copenhagen
Which country won the UEFA Euro 2004 men's championship?|Greece|Portugal|Spain|Czech Republic
Which country won the first FIFA Confederations Cup under its original 1992 King Fahd Cup name?|Argentina|Saudi Arabia|Brazil|France
Which female athlete was the first to win Olympic gold in women's boxing in 2012 in the flyweight division?|Nicola Adams|Mary Kom|Katie Taylor|Claressa Shields
Which country hosted the 1995 Rugby World Cup?|South Africa|Australia|New Zealand|England
Which sport awards the Uber Cup?|Badminton|Table tennis|Tennis|Squash
Which country hosted the 1988 Summer Olympics?|South Korea|Japan|China|Australia
Which Indian chess player became the country's first grandmaster?|Viswanathan Anand|Koneru Humpy|Pentala Harikrishna|Vidit Gujrathi
Which nation won the 1954 men's FIFA World Cup?|West Germany|Hungary|Brazil|Uruguay
Which country won the 1996 men's Cricket World Cup?|Sri Lanka|Australia|India|Pakistan''',topic='sports')
block('GK',5,'''Which treaty ended the Thirty Years' War in 1648?|Peace of Westphalia|Treaty of Utrecht|Treaty of Tordesillas|Treaty of Versailles
Which emperor established the Mughal Empire in India after the First Battle of Panipat?|Babur|Akbar|Humayun|Jahangir
Which city was formerly called Edo?|Tokyo|Kyoto|Osaka|Nagoya
Who was the first woman to receive a Nobel Prize?|Marie Curie|Bertha von Suttner|Selma Lagerlöf|Jane Addams
The Pantheon in Rome was rebuilt in its present form during whose reign?|Hadrian|Augustus|Nero|Trajan
Which civilisation developed the ancient city of Mohenjo-daro?|Indus Valley civilisation|Mesopotamian civilisation|Minoan civilisation|Egyptian civilisation
Which empire had a ruler named Mansa Musa?|Mali Empire|Songhai Empire|Ghana Empire|Benin Empire
Which Indian reformer founded the Brahmo Samaj?|Raja Ram Mohan Roy|Swami Dayananda Saraswati|Swami Vivekananda|Ishwar Chandra Vidyasagar
Which country was formerly called Abyssinia?|Ethiopia|Eritrea|Somalia|Sudan
Which conference in 1944 established the framework for the IMF and World Bank?|Bretton Woods Conference|Yalta Conference|Potsdam Conference|Bandung Conference
Which historical figure is associated with the Arthashastra?|Kautilya|Kalidasa|Banabhatta|Patanjali
Which ruler of the Delhi Sultanate transferred the capital to Daulatabad?|Muhammad bin Tughlaq|Alauddin Khalji|Iltutmish|Firoz Shah Tughlaq''',topic='history')
# Riddles: original phrasings of familiar concepts, with a definite answer among the options.
block('Riddle',1,'''I have hands that never clap and a face that never smiles. What am I?|Clock|Mirror|Glove|Statue
I hold a meal without eating it and sit flat on the table. What am I?|Plate|Cup|Spoon|Fork
I travel from hand to hand and open a lock without speaking. What am I?|Key|Coin|Ticket|Letter
My teeth never bite, and I run through your hair. What am I?|Comb|Saw|Zipper|Fork
I disappear as I help remove pencil mistakes. What am I?|Eraser|Ruler|Sharpener|Pen
I open above your head when the clouds begin to cry. What am I?|Umbrella|Tent|Hat|Scarf
I have pages and a spine but no bones. What am I?|Book|Notebook cover|Calendar|Clipboard
I grow shorter every time I write on paper. What am I?|Pencil|Pen cap|Ruler|Paintbrush
I let you look outside without opening a door. What am I?|Window|Mirror|Curtain|Clock
I carry your shoes but never take a step myself. What am I?|Shoe rack|Bicycle|Sock|Doormat
I keep your food cool yet never eat a meal. What am I?|Refrigerator|Oven|Toaster|Kettle
I follow your feet on sunny days but vanish in complete darkness. What am I?|Shadow|Footprint|Echo|Reflection
I have a neck and a cap but no head. You can drink from me. What am I?|Bottle|Bowl|Plate|Straw
I ring without wearing jewellery and let you talk to distant friends. What am I?|Telephone|Doorbell|Clock|Radio
I have a tongue but never speak, and I am worn on your foot. What am I?|Shoe|Glove|Hat|Belt
I show your face but never learn your name. What am I?|Mirror|Radio|Watch|Curtain''')
block('Riddle',3,'''I get wetter as I make something dry. What am I?|Towel|Soap|Comb|Brush
I can cross the world while stuck in the corner of an envelope. What am I?|Postage stamp|Address|Signature|Paper clip
I have a bed but do not sleep, and a mouth but do not eat. What am I?|River|Cave|Mountain|Forest
I have branches but neither leaves nor fruit; people come to me for accounts. What am I?|Bank|Library|Bakery|Station
The more sand falls through me, the less time I have left. What am I?|Hourglass|Compass|Thermometer|Barometer
I can be broken without being touched, especially if someone fails to keep me. What am I?|Promise|Glass|Lock|Window
I answer your voice with the same words, but never begin the conversation. What am I?|Echo|Shadow|Radio|Letter
I can hold thousands of words without saying a single one aloud. My leaves are made of paper. What am I?|Dictionary|Microscope|Telephone|Clock
I have a head and a tail but no body, and can pay for a purchase. What am I?|Coin|Banknote|Key|Button
I run around a garden but never move an inch. What am I?|Fence|Gardener|Hose|Wheel
I open my mouth when you pull two sides apart, and close it as they meet. You find me on a jacket. What am I?|Zipper|Button|Pocket|Sleeve
I have a single eye but need thread rather than sight. What am I?|Needle|Safety pin|Scissors|Button
I am full of holes but can soak up water. What am I?|Sponge|Sieve|Net|Colander
You may catch me in winter, but you cannot throw me. What am I?|A cold|A ball|A scarf|A snowflake
I have a crown but no kingdom, and a rind with many little eyes. What am I?|Pineapple|Mango|Orange|Banana
I always point north when left to settle, but I never go anywhere myself. What am I?|Compass needle|Clock hand|Wind vane|Ruler
I have cities and roads yet no cars, no people and no buildings. What am I?|Map|Photograph|Diary|Newspaper
I must be cracked before I can be cooked as an omelette. What am I?|Egg|Coconut|Walnut|Peanut
I have an endless appetite for fuel, but a bucket of water may put me out. What am I?|Fire|Wind|Snow|Sand
I can fill a room without taking up any floor space and disappear at the flip of a switch. What am I?|Light|Smoke|Furniture|Dust''')
# Dated, independently phrased current affairs. Sources are retained in question_pool.json.
block('Current affairs',2,'''Which country won the men's FIFA World Cup in 2026?|Spain|Argentina|France|Brazil
Which team finished runner-up at the men's FIFA World Cup in 2026?|Argentina|Spain|Germany|Portugal
Which month was the men's FIFA World Cup final played in 2026?|July|June|August|September''','https://www.fifa.com/en/articles/final-tournament-standings',topic='football2026')
block('Current affairs',4,'''Who scored Spain's winning goal in the 2026 men's FIFA World Cup final?|Ferran Torres|Rodri|Lamine Yamal|Pedri
Where was the final of the 2026 men's FIFA World Cup staged?|New York New Jersey Stadium|Estadio Azteca|SoFi Stadium|BC Place''','https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/spain-argentina-final-report-highlights',topic='football2026')
block('Current affairs',2,'''Which country won the 2026 men's T20 Cricket World Cup?|India|New Zealand|Australia|South Africa
Which team faced India in the 2026 men's T20 World Cup final?|New Zealand|Australia|England|Pakistan''','https://www.icc-cricket.com/tournaments/mens-t20-world-cup-2026/news/live-india-new-zealand-chase-world-cup-glory?appview=true',topic='cricket2026')
block('Current affairs',4,'''Which city staged the 2026 men's T20 Cricket World Cup final?|Ahmedabad|Mumbai|Colombo|Kolkata
Which Indian bowler took four wickets for 15 runs in the 2026 men's T20 World Cup final?|Jasprit Bumrah|Arshdeep Singh|Kuldeep Yadav|Hardik Pandya''','https://www.icc-cricket.com/tournaments/mens-t20-world-cup-2026/news/live-india-new-zealand-chase-world-cup-glory?appview=true',topic='cricket2026')
block('Current affairs',2,'''Which country hosted the 2026 Winter Olympics?|Italy|France|Canada|Switzerland
Which country topped the overall medal table at the 2026 Winter Olympics?|Norway|United States|Netherlands|Italy''','https://milanocortina2026.coni.it/en/italia-team/previous-olympic-games/olympic-games/gioco/61%3AMilano_Cortina_2026.html',topic='winter2026')
block('Current affairs',4,'''Which country did skier Lucas Pinheiro Braathen represent when he won a historic Winter Olympic medal in 2026?|Brazil|Norway|Argentina|Chile
Which country placed second by total medals at the 2026 Winter Olympics?|United States|Italy|Germany|Netherlands''','https://milanocortina2026.coni.it/en/italia-team/previous-olympic-games/olympic-games/gioco/61%3AMilano_Cortina_2026.html',topic='winter2026')
block('Current affairs',2,'''Which country hosted the 2026 Asian Games?|Japan|China|South Korea|Thailand
Which country topped the medal table at the 2026 Asian Games?|China|Japan|South Korea|India''','https://timesofindia.indiatimes.com/sports/asian-games/medal-tally',topic='asian2026')
block('Current affairs',4,'''Which edition of the Asian Games took place in Japan in 2026?|20th|18th|19th|21st
Which Japanese city co-hosted the 2026 Asian Games with Aichi Prefecture?|Nagoya|Osaka|Kyoto|Sapporo''','https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2319703&lang=1&reg=3',topic='asian2026')
block('Current affairs',2,'''Which city hosted the 2026 Commonwealth Games?|Glasgow|Birmingham|Gold Coast|Auckland
Which Indian weightlifter won India's first gold medal at the Glasgow 2026 Commonwealth Games?|Mirabai Chanu|Punam Yadav|Bindyarani Devi|Sanjita Chanu''','https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=159409&id=159409&lang=1&reg=48',topic='cwg2026')
block('Current affairs',4,'''In which month did the Glasgow 2026 Commonwealth Games begin?|July|May|June|August''','https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=159409&id=159409&lang=1&reg=48',topic='cwg2026')
block('Current affairs',2,'''Which country adopted the euro as its currency in January 2026?|Bulgaria|Poland|Hungary|Romania
Which city hosted Expo 2025 in Japan?|Osaka|Tokyo|Nagoya|Yokohama''','',topic='world')
pool[-2]['source']='https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr260101~c830245e42.en.html';pool[-2]['topic']='euro2026'
pool[-1]['source']='https://www.expo2025.or.jp/en/overview/';pool[-1]['topic']='expo2025'
block('Current affairs',4,'''What number euro-area member did Bulgaria become in January 2026?|21st|19th|20th|22nd''','https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr260101~c830245e42.en.html',topic='euro2026')
block('Current affairs',4,'''What was the name of Expo 2025 Osaka's official mascot?|MYAKU-MYAKU|Miraitowa|Someity|Kumamon''','https://www.expo2025.or.jp/en/overview/Character/',topic='expo2025')
block('Current affairs',2,'''Which country hosted the COP30 UN climate conference in 2025?|Brazil|France|Egypt|Azerbaijan
Which country hosted the COP31 UN climate conference in November 2026?|Türkiye|Brazil|Germany|Australia
Which country hosted the G7 summit in June 2026?|France|Canada|Italy|Germany
Which country held the G20 presidency in 2026?|United States|South Africa|Brazil|India''','https://www.un.org/en/node/238917',topic='summits')
pool[-4]['source']='https://www.un.org/en/climatechange/cop30';pool[-4]['topic']='cop30'
pool[-3]['topic']='cop31';pool[-2]['source']='https://www.elysee.fr/en/emmanuel-macron/2026-g7-summit-in-evian';pool[-2]['topic']='g7'
pool[-1]['source']='https://www.g20.utoronto.ca/index.htm';pool[-1]['topic']='g20'
block('Current affairs',4,'''Which Brazilian city hosted COP30 in November 2025?|Belém|Rio de Janeiro|Brasília|São Paulo''','https://www.un.org/en/climatechange/cop30',topic='cop30')
block('Current affairs',4,'''Which city hosted the COP31 climate conference in November 2026?|Antalya|Istanbul|Ankara|Izmir''','https://www.un.org/en/node/238917',topic='cop31')
block('Current affairs',4,'''Which French town hosted the G7 summit in June 2026?|Évian|Cannes|Nice|Bordeaux''','https://www.elysee.fr/en/emmanuel-macron/2026-g7-summit-in-evian',topic='g7')
block('Current affairs',2,'''Which city hosted the 2026 Eurovision Song Contest?|Vienna|Stockholm|Basel|Liverpool
Which country won the 2026 Eurovision Song Contest?|Bulgaria|Austria|Israel|Romania''','https://www.eurovision.com/eurovision-song-contest/vienna-2026/',topic='eurovision')
block('Current affairs',4,'''Which performer won the 2026 Eurovision Song Contest?|DARA|JJ|Noam Bettan|Alexander Rybak
Which song won the 2026 Eurovision Song Contest?|Bangaranga|Michelle|Choke Me|Wasted Love''','https://www.eurovision.com/stories/dara-wins-the-eurovision-song-contest-2026-for-bulgaria/',topic='eurovision')
block('Current affairs',2,'''Which city hosted the World Health Assembly in May 2026?|Geneva|Paris|Rome|Brussels''','https://www.who.int/news/item/18-05-2026-world-health-assembly-opens-in-geneva--switzerland',topic='wha')
block('Current affairs',4,'''Which novel won the 2026 Booker Prize?|The End of Everything|Taiwan Travelogue|Flesh|Orbital
Who won the 2026 Booker Prize?|M. John Harrison|David Szalay|Samantha Harvey|Paul Lynch''','https://thebookerprizes.com/media-centre/press-releases/the-end-of-everything-by-m-john-harrison-wins-the-booker-prize-2026',topic='booker2026')
block('Current affairs',4,'''Which novel won the 2026 International Booker Prize?|Taiwan Travelogue|Heart Lamp|Kairos|Time Shelter
Who translated the 2026 International Booker Prize winner Taiwan Travelogue into English?|Lin King|Jennifer Croft|Michael Hofmann|Angela Rodel''','https://thebookerprizes.com/media-centre/press-releases/taiwan-travelogue-by-yang-shuang-zi-translated-by-lin-king-wins-the',topic='ibooker2026')
block('Current affairs',2,'''Which space agency led the Artemis II crewed lunar mission in 2026?|NASA|ESA|ISRO|JAXA
Which celestial body did the Artemis II astronauts fly around in 2026?|Moon|Mars|Venus|Mercury''','https://www.nasa.gov/mission/artemis-ii/',science=True,topic='artemis')
block('Current affairs',4,'''What was the name of the spacecraft used by the Artemis II crew in 2026?|Orion|Dragon|Soyuz|Starliner
Which country was represented by astronaut Jeremy Hansen on Artemis II?|Canada|Australia|United Kingdom|Germany
In which ocean did the Artemis II crew splash down in April 2026?|Pacific Ocean|Atlantic Ocean|Indian Ocean|Arctic Ocean''','https://www.nasa.gov/mission/artemis-ii/',science=True,topic='artemis')
block('Current affairs',4,'''Which country hosted the July 2026 UNESCO World Heritage Committee session in Busan?|South Korea|Japan|China|Thailand''','https://www.unesco.org/en/articles/unesco-world-heritage-25-new-sites-inscribed?hub=761',topic='unesco2026')
block('Current affairs',2,'''Which city hosted the World Economic Forum annual meeting in January 2026?|Davos|Geneva|Zurich|Basel
Which city hosted the UN General Assembly high-level week in September 2026?|New York|Geneva|Vienna|Paris''','https://www.un.org/en/academic-impact/2026-calendar-selected-united-nations-events',topic='un2026')
block('Current affairs',2,'''Which nation won the 2025 ICC Women's Cricket World Cup?|India|Australia|England|South Africa
Which nation finished runner-up at the 2025 ICC Women's Cricket World Cup?|South Africa|England|Australia|New Zealand''','https://www.icc-cricket.com/news/india-clinch-historic-first-icc-women-s-cricket-world-cup-title',topic='wcricket2025')
block('Current affairs',4,'''Which player broke the single-tournament runs record during the 2025 Women's Cricket World Cup?|Laura Wolvaardt|Smriti Mandhana|Alyssa Healy|Nat Sciver-Brunt''','https://www.icc-cricket.com/news/india-clinch-historic-first-icc-women-s-cricket-world-cup-title',topic='wcricket2025')
block('Current affairs',2,'''Which club won the 2025 FIFA Club World Cup?|Chelsea|Paris Saint-Germain|Real Madrid|Manchester City
Which club faced Chelsea in the 2025 FIFA Club World Cup final?|Paris Saint-Germain|Inter Milan|Bayern Munich|Real Madrid''','https://www.fifa.com/en/tournaments/mens/club-world-cup/usa-2025/articles/knockout-stage-bracket-play-offs-match-schedule',topic='club2025')
block('Current affairs',4,'''Who received the Golden Ball award at the 2025 FIFA Club World Cup?|Cole Palmer|Désiré Doué|Gonzalo García|Kylian Mbappé''','https://www.fifa.com/en/news/articles/tournaments-review-2025',topic='club2025')
block('Current affairs',2,'''Which film won Best Picture at the Academy Awards in 2025?|Anora|The Brutalist|Conclave|Wicked
Which film won Best Picture at the Academy Awards in 2026?|One Battle After Another|Anora|The Brutalist|Conclave''','https://www.oscars.org/oscars/ceremonies/2025',topic='oscars2025')
pool[-1]['source']='https://www.oscars.org/oscars/ceremonies/2026';pool[-1]['topic']='oscars2026'
block('Current affairs',4,'''Who won the Best Actor Oscar in 2025?|Adrien Brody|Timothée Chalamet|Ralph Fiennes|Colman Domingo
Who won the Best Actress Oscar in 2025?|Mikey Madison|Demi Moore|Cynthia Erivo|Karla Sofía Gascón''','https://www.oscars.org/oscars/ceremonies/2025',topic='oscars2025')
block('Current affairs',4,'''Which actress received an acting Oscar at the 2026 Academy Awards?|Jessie Buckley|Mikey Madison|Emma Stone|Michelle Yeoh''','https://www.oscars.org/oscars/ceremonies/2026',topic='oscars2026')
block('Current affairs',4,'''Which novel won the 2025 Booker Prize?|Flesh|Orbital|The Seven Moons of Maali Almeida|Prophet Song
Who wrote the 2025 Booker Prize-winning novel Flesh?|David Szalay|Paul Lynch|Samantha Harvey|Douglas Stuart''','https://thebookerprizes.com/media-centre/press-releases/flesh-by-david-szalay-wins-the-booker-prize-2025',topic='booker2025')
block('Current affairs',2,'''Which Indian short-story collection won the 2025 International Booker Prize?|Heart Lamp|The God of Small Things|The Guide|A Fine Balance''','https://thebookerprizes.com/the-booker-library/prize-years/international/2025',topic='ibooker2025')
block('Current affairs',4,'''Which language was Heart Lamp originally written in?|Kannada|Tamil|Telugu|Malayalam
Who wrote Heart Lamp, the 2025 International Booker Prize winner?|Banu Mushtaq|Anita Desai|Kiran Desai|Arundhati Roy
Who translated Heart Lamp into English?|Deepa Bhasthi|Daisy Rockwell|Arunava Sinha|Anita Nair''','https://thebookerprizes.com/the-booker-library/prize-years/international/2025',topic='ibooker2025')
block('Current affairs',2,'''Which city hosted the 2025 UN Ocean Conference?|Nice|Lisbon|Brest|Marseille''','https://sdgs.un.org/topics/oceans-and-seas',topic='ocean2025')
block('Current affairs',4,'''Which country co-hosted the 2025 UN Ocean Conference with France?|Costa Rica|Portugal|Chile|Japan''','https://sdgs.un.org/topics/oceans-and-seas',topic='ocean2025')
block('Current affairs',2,'''Which celestial body did the Blue Ghost spacecraft land on in March 2025?|Moon|Mars|Venus|Mercury''','https://www.nasa.gov/news-release/touchdown-carrying-nasa-science-fireflys-blue-ghost-lands-on-moon/',science=True,topic='blueghost')
block('Current affairs',4,'''Which company built the Blue Ghost lunar lander that landed in March 2025?|Firefly Aerospace|SpaceX|Blue Origin|Rocket Lab''','https://www.nasa.gov/news-release/touchdown-carrying-nasa-science-fireflys-blue-ghost-lands-on-moon/',science=True,topic='blueghost')
# Add more everyday GK to reduce dependence on geography.
block('GK',1,'''What do the letters WWW stand for in a website address?|World Wide Web|World Web Window|Wide World Wireless|Web World Work
Which tool is used to measure temperature?|Thermometer|Barometer|Speedometer|Compass
Which organisation is responsible for issuing Indian banknotes except the one-rupee note?|Reserve Bank of India|State Bank of India|SEBI|NITI Aayog
Which language is primarily spoken in Brazil?|Portuguese|Spanish|French|Italian
Which device is commonly used to scan a product barcode at a checkout?|Barcode reader|Projector|Printer|Router
Which document identifies a person for international travel?|Passport|Library card|School report|Railway ticket
Which word describes a book about someone's life written by another person?|Biography|Autobiography|Dictionary|Atlas
Which term is used for a story told through a series of drawn panels?|Comic|Atlas|Almanac|Index
What is the name of India's national calendar month that begins around March 22?|Chaitra|Kartika|Ashadha|Magha
Which language is most commonly associated with the greeting Bonjour?|French|German|Italian|Spanish''',topic='everyday')
block('GK',2,'''What does ATM stand for?|Automated Teller Machine|Automatic Transfer Mode|Account Transaction Monitor|Advanced Ticket Machine
Which term describes a word with the opposite meaning to another word?|Antonym|Synonym|Homonym|Acronym
Which international organisation is abbreviated as UNICEF?|United Nations Children's Fund|United Nations Cultural Fund|International Monetary Fund|World Food Programme
Which international organisation has a red cross as one of its recognised humanitarian emblems?|International Red Cross and Red Crescent Movement|UNESCO|International Olympic Committee|World Trade Organization
Which word describes a book of maps?|Atlas|Dictionary|Thesaurus|Anthology
Which dance is commonly performed at Punjabi harvest celebrations?|Bhangra|Garba|Kathakali|Odissi
Which Indian state is associated with the classical dance Bharatanatyam?|Tamil Nadu|Kerala|Odisha|Assam
Which festival is associated with the traditional pookalam flower arrangements?|Onam|Pongal|Baisakhi|Lohri
Which country's traditional food includes kimchi?|South Korea|Japan|China|Vietnam
Which cuisine is associated with the dish paella?|Spanish|Italian|Greek|French
Which bread is traditionally baked in a tandoor?|Naan|Pita|Focaccia|Baguette
Which musical instrument is commonly used in Scottish pipe bands?|Bagpipes|Trumpet|Accordion|Harmonica
Which traditional Indian art uses patterns made on the floor with coloured powders?|Rangoli|Madhubani|Warli|Pattachitra
What is the name of the upper house of India's Parliament?|Rajya Sabha|Lok Sabha|Vidhan Sabha|Gram Sabha
Which abbreviation refers to a portable document format?|PDF|PNG|MP3|CSV
Which country uses the rupee named after Nepal?|Nepal|Bhutan|Sri Lanka|Bangladesh''',topic='everyday')
block('GK',3,'''Which UN organisation is concerned with education, science and culture?|UNESCO|UNICEF|WHO|ILO
Which city is the headquarters of the International Olympic Committee?|Lausanne|Geneva|Zurich|Bern
Which city hosts the headquarters of the International Court of Justice?|The Hague|Brussels|Geneva|Vienna
Which institution regulates the securities market in India?|SEBI|RBI|NABARD|IRDAI
Which international body is responsible for coordinating global public health?|WHO|UNESCO|WTO|ILO
What is the term for a list of books and sources cited in a publication?|Bibliography|Glossary|Index|Preface
What type of poem traditionally has three lines in the Japanese form?|Haiku|Sonnet|Ballad|Ode
What is the term for a word formed from the initial letters of a phrase, pronounced as a word?|Acronym|Palindrome|Antonym|Anagram
Which cuisine features the dish hummus?|Middle Eastern|Scandinavian|Caribbean|Japanese
Which Indian state is traditionally associated with the Pattachitra paintings of Raghurajpur?|Odisha|Bihar|Gujarat|Punjab
Which language is associated with the medieval literary work The Divine Comedy?|Italian|French|Spanish|German
Which language family includes Hindi and Bengali?|Indo-European|Dravidian|Uralic|Sino-Tibetan
Which script is used to write modern Punjabi in Indian Punjab?|Gurmukhi|Devanagari|Bengali|Tamil
Which traditional Japanese theatre is associated with elaborate makeup and costumes?|Kabuki|Flamenco|Kathak|Commedia dell'arte
Which international organisation deals with rules of trade between nations?|WTO|WHO|UNICEF|UNESCO
Which Indian state is known for the Madhubani painting tradition?|Bihar|Rajasthan|Kerala|Odisha''',topic='everyday')
block('GK',4,'''Where is the headquarters of the International Labour Organization?|Geneva|Rome|Vienna|Paris
Which United Nations agency has its headquarters in Rome and focuses on food and agriculture?|FAO|UNESCO|UNICEF|UNHCR
Which city is home to the headquarters of Interpol?|Lyon|Paris|Brussels|The Hague
Which Indian constitutional body conducts elections to Parliament?|Election Commission of India|Union Public Service Commission|Finance Commission|NITI Aayog
Which language is the main source of the English word karaoke?|Japanese|Korean|Mandarin|Thai
Which Indian traditional painting style is named after a tribal community of Maharashtra?|Warli|Madhubani|Kalamkari|Pattachitra
Which term refers to the art of decorative handwriting?|Calligraphy|Cartography|Typography|Choreography
Which organisation is associated with the international postal system?|Universal Postal Union|International Maritime Organization|World Trade Organization|International Telecommunication Union
Which Indian classical music tradition is predominant in southern India?|Carnatic|Hindustani|Ghazal|Qawwali
Which city is known for the traditional Venetian glassmaking island of Murano?|Venice|Florence|Genoa|Naples
Which language is the source of the word algebra through its historical mathematical literature?|Arabic|Latin|Greek|French
Which international organisation uses the abbreviation IAEA?|International Atomic Energy Agency|International Air Transport Association|International Energy Agency|International Labour Organization''',topic='everyday')
block('GK',5,'''Which city houses the headquarters of the International Maritime Organization?|London|Geneva|Paris|Brussels
Which city hosts the headquarters of the Organisation for Economic Co-operation and Development?|Paris|Brussels|Geneva|Berlin
Which Indian language was the original language of the Tirukkural?|Tamil|Kannada|Sanskrit|Telugu
Which country is associated with the traditional string instrument called the koto?|Japan|China|India|Korea
Which traditional Italian musical term means gradually becoming louder?|Crescendo|Diminuendo|Adagio|Staccato
Which literary term describes the repetition of initial consonant sounds in nearby words?|Alliteration|Assonance|Hyperbole|Metaphor
Which Indian state is associated with the traditional blue pottery of Jaipur?|Rajasthan|Gujarat|Punjab|Uttar Pradesh
Which Indian festival is associated with the boat race known as Vallam Kali?|Onam|Pongal|Bihu|Lohri
Which city is home to the Uffizi Gallery?|Florence|Rome|Venice|Milan
Which international organisation is headquartered in Vienna and coordinates cooperation on oil production among its members?|OPEC|OECD|WTO|ASEAN
Which Indian classical dance form originated in the state now called Andhra Pradesh?|Kuchipudi|Kathakali|Odissi|Sattriya
What is the term for a literary work that imitates another work for comic effect?|Parody|Elegy|Memoir|Allegory''',topic='everyday')
block('Riddle',1,'''I am a little house for letters, but I have no rooms or windows. What am I?|Envelope|Postbox|Notebook|Wallet
I make toast from bread, yet never eat breakfast. What am I?|Toaster|Kettle|Blender|Grater
I am a tiny roof that keeps the top of your head warm. What am I?|Hat|Scarf|Shoe|Glove
I have a handle and hold tea, but have no hand. What am I?|Cup|Saucer|Spoon|Plate
I wear a label and sit on a shelf with other stories. What am I?|Library book|Shoebox|Candle|Flowerpot
I hang on the wall and show the days and months. What am I?|Calendar|Mirror|Painting|Clock
I keep coins together without being a bank. I fit into a pocket. What am I?|Wallet|Suitcase|Bookshelf|Basket
I sit at your desk with keys but unlock no doors, and help you type. What am I?|Keyboard|Mouse|Monitor|Printer
I stand on one leg and help a photographer hold a camera steady. What am I?|Monopod|Tripod|Camera lens|Picture frame
I have a handle and sweep the floor but never walk around the room. What am I?|Broom|Chair|Bucket|Curtain''')
block('Riddle',3,'''I am a silent guard between two pages, keeping your place until you return. What am I?|Bookmark|Book cover|Index|Title page
My job is to make a mark disappear without making the whole page disappear. What am I?|Eraser|Glue stick|Stapler|Paper clip
You see me in a lake, but if you reach for me, all you touch is water. What am I?|Reflection|Footprint|Shadow|Echo
I can follow a road without travelling; the pen that draws me never drives. What am I?|Line on a map|Car tyre|Traffic light|Road sign
I join sheets of paper using a little metal bridge. What am I?|Stapler|Hole punch|Scissors|Ruler
I swallow a letter through a narrow slot, then wait for someone to collect it. What am I?|Postbox|Envelope|Printer|Folder
I have a round face, but I measure weight instead of time. What am I?|Dial weighing scale|Clock|Compass|Barometer
I help you hear a person across a room without making them any louder to everyone else. What am I?|Headphones|Megaphone|Loudspeaker|Microphone
I open like a book, but inside there is a screen and a keyboard. What am I?|Laptop|Tablet|Television|Desktop monitor
I hold a door open without hands and sit quietly on the floor. What am I?|Doorstop|Doorknob|Hinge|Lock
I have a narrow neck and a wide body, and my purpose is to hold flowers. What am I?|Vase|Teapot|Jug|Water bottle
I have four wheels and help carry shopping, yet I have no engine. What am I?|Shopping trolley|Bus|Car|Motorcycle''')

# Final editorial exclusions (ambiguous, overly obscure, or giveaway wording).
exclude=['Which country contains the city of Merv?', 'Which country is home to the ancient city of Merv?', 'Which country is home to the ancient site of Persepolis?', 'Which country contains the historic city of Kairouan?', 'Which country uses the rupee named after Nepal?', 'Which city is home to the historic', 'Which Indian state is associated with the traditional blue pottery of Jaipur?', 'Which Indian state is associated with the traditional blue pottery of Jaipur?', 'Which instrument is played by blowing across', 'Which traditional dish is made by steaming fermented', 'Which city is known for the traditional Venetian', 'Which Indian state is traditionally associated with the Pattachitra paintings of Raghurajpur?', 'I wear a label and sit on a shelf', 'I am a tiny roof', 'I am a little house for letters', 'I stand on one leg', 'I help you hear a person across', 'I have a narrow neck and a wide body', 'I have a handle and hold tea', 'I carry your shoes', 'I can hold thousands of words', 'I have a round face, but I measure weight', 'I can follow a road without travelling', 'I have a head and a tail but no body', 'My job is to make a mark disappear', 'I make toast from bread', 'I must be cracked', 'Which city hosted the 1995 Rugby World Cup?', 'Which country won the first FIFA Confederations Cup', 'Which female athlete was the first to win Olympic gold', 'Which international organisation is headquartered in Vienna and coordinates cooperation on oil production', 'Which Indian state is traditionally associated with the Pattachitra']
pool[:]=[x for x in pool if not any(x['row'][0].startswith(q) for q in exclude)]
# Remove exact prompt overlaps with the replaced shipped bank.
old_prompts = {"Which city is home to the Eiffel Tower?", "Which continent contains the Sahara Desert?", "Which country is home to the pyramids of Giza?", "Which river flows through London?", "Which river flows through Paris?", "Who wrote The Jungle Book?", "Who painted the Mona Lisa?", "Who wrote Pride and Prejudice?"}
pool[:]=[x for x in pool if x['row'][0] not in old_prompts]

# Explicitly classify science and technology items conservatively; the set builder caps them.
for x in pool:
    if any(t in x['row'][0] for t in ('Moon','temperature','Atomic Energy Agency','Blue Ghost','Artemis','space agency','celestial body','astronaut','spacecraft','compass needle','point north','appetite for fuel')) or x['row'][1] in ('Fire','Light','Compass needle','Thermometer'):
        x['science']=True
# Build the 300 sets with least-used eligible questions, random tie breaks, balanced topics.
# No repeated question within a set; a single current-affairs story cannot appear twice in one set.
assert len({x['row'][0].casefold() for x in pool})==len(pool)
counts=collections.Counter();sets=[];signatures=set();manifest=[]
for n in range(300):
    chosen=[]; topics=collections.Counter()
    # 2 riddles, 2 current affairs, 11 GK; 3 questions per difficulty band.
    for level,cat in [(1,'Riddle'),(1,'GK'),(1,'GK'),(2,'GK'),(2,'Current affairs'),(2,'GK'),(3,'GK'),(3,'Riddle'),(3,'GK'),(4,'GK'),(4,'Current affairs'),(4,'GK'),(5,'GK'),(5,'GK'),(5,'GK')]:
        eligible=[i for i,x in enumerate(pool) if x['level']==level and x['category']==cat and i not in chosen and not (x['science'] and any(pool[j]['science'] for j in chosen)) and not (cat=='Current affairs' and topics[x['topic']]) and not (cat=='GK' and topics[x['topic']]>=4)]
        if not eligible: raise RuntimeError((n,level,cat,topics))
        # spread GK topics within each match while distributing appearances across the entire bank
        i=min(eligible,key=lambda i:(topics[pool[i]['topic']] if cat=='GK' else 0,counts[i],rng.random()))
        chosen.append(i);counts[i]+=1;topics[pool[i]['topic']]+=1
    assert len(chosen)==len(set(chosen))==15
    assert sum(pool[i]['science'] for i in chosen)<=1
    assert sum(pool[i]['category']=='Current affairs' for i in chosen)==2
    assert sum(pool[i]['category']=='Riddle' for i in chosen)==2
    assert len(set(pool[i]['topic'] for i in chosen if pool[i]['category']=='GK'))>=3
    sig=tuple(chosen);assert sig not in signatures;signatures.add(sig)
    sets.append([pool[i]['row'] for i in chosen]);manifest.append(chosen)
(ROOT/'questions.js').write_text('// Rebuilt question bank, 2026-11-25. 300 sets; questions reused across sets, correct answer first.\nconst QUESTION_SETS = '+json.dumps(sets,ensure_ascii=False,separators=(',',':'))+';\nconst BANK = [...new Map(QUESTION_SETS.flat().map(q => [q[0], q])).values()];\n',encoding='utf-8')
(ROOT/'question_pool.json').write_text(json.dumps({'as_of':'2026-11-25','questions':pool,'sets':manifest},ensure_ascii=False,indent=2),encoding='utf-8')
print('Unique pool:',len(pool),'used:',len(counts),'categories:',collections.Counter(x['category'] for x in pool),'levels:',collections.Counter(x['level'] for x in pool),'slots:',sum(len(s) for s in sets),'distinct sets:',len(signatures),'repeat range:',min(counts.values()),max(counts.values()))
print('Set 1:',json.dumps(sets[0],ensure_ascii=False))
