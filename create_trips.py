import os, sys, time
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'personal_manager_web.settings')
sys.path.insert(0, 'c:/work/python3/personal_manager_web')

import django
django.setup()

import urllib.request
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from core.models import Trip, TripActivity, TripBooking, TripPlace, TripPhoto, TripTimetable

user = User.objects.get(username='Zwe')
print(f'Creating trips for: {user.username}')

def download_photo(seed, w=800, h=600):
    try:
        url = f'https://picsum.photos/seed/{seed}/{w}/{h}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.read()
    except Exception as e:
        print(f'  Photo download failed: {e}')
        return None

trips_data = [

  # 1. TOKYO
  dict(
    info=dict(name='Tokyo City Explorer', destination='Tokyo, Japan',
              start_date='2026-04-10', end_date='2026-04-12', budget=60000,
              notes='3-day Tokyo: Shibuya, Asakusa, Akihabara, teamLab, Harajuku. Mix of culture and modern city life.'),
    places=[
      ('Shibuya Crossing', 'World famous scramble crossing. Best at night.', 35.6595, 139.7004),
      ('Senso-ji Temple', 'Tokyos oldest temple in Asakusa. Free entry.', 35.7147, 139.7966),
      ('Akihabara Electric Town', 'Electronics, anime, manga paradise.', 35.7022, 139.7741),
      ('Harajuku Takeshita Street', 'Quirky fashion street, crepe shops.', 35.6702, 139.7027),
      ('teamLab Borderless', 'Digital art museum. Book in advance. Y3,200.', 35.6253, 139.7837),
      ('Shinjuku Gyoen', 'Beautiful national garden. Cherry blossoms in April.', 35.6852, 139.7100),
    ],
    timetable=[
      ('2026-04-10','08:00','09:30','Arrive Tokyo, check in near Shinjuku','Shinjuku','Hotel check-in or luggage drop.',2000),
      ('2026-04-10','10:00','12:00','Shinjuku Gyoen Garden','Shinjuku Gyoen','April cherry blossoms. Entry Y500.',500),
      ('2026-04-10','12:30','13:30','Lunch: Ichiran Ramen Shinjuku','Shinjuku','Famous solo ramen. Y1,000.',1000),
      ('2026-04-10','14:00','17:00','Harajuku & Meiji Shrine','Harajuku','Takeshita Street then Meiji Shrine (free).',500),
      ('2026-04-10','18:00','20:00','Shibuya Crossing & Shibuya Sky','Shibuya','Rooftop view Y2,000.',2000),
      ('2026-04-10','20:30','22:00','Dinner: Genki Sushi Shibuya','Shibuya','Conveyor belt sushi Y1,500.',1500),
      ('2026-04-11','09:00','12:00','Senso-ji Temple & Nakamise Street','Asakusa','Oldest temple, free. Buy snacks.',1000),
      ('2026-04-11','14:00','17:00','Akihabara Electric Town','Akihabara','Anime goods, retro games. Y3,000.',3000),
      ('2026-04-11','18:00','21:00','teamLab Borderless','Odaiba','Digital art. Y3,200.',3200),
      ('2026-04-12','09:00','11:00','Tsukiji Outer Market breakfast','Tsukiji','Fresh sushi breakfast. Y1,500.',1500),
      ('2026-04-12','13:00','15:00','Odaiba Seaside walk','Odaiba','Free. Rainbow Bridge views.',0),
    ],
    activities=[
      ('Day 1','Shinjuku Gyoen cherry blossoms',500),
      ('Day 1','Shibuya Crossing night photo',0),
      ('Day 2','Senso-ji Temple visit',0),
      ('Day 2','Akihabara anime shopping',3000),
      ('Day 2','teamLab digital art',3200),
      ('Day 3','Tsukiji sushi breakfast',1500),
    ],
    bookings=[
      ('Hotel','Shinjuku Granbell Hotel','2026-04-10','2026-04-12','',8000,'2 nights. Great Shinjuku location.'),
      ('Flight','Narita → Shinjuku (N\'EX train)','2026-04-10','2026-04-10','',3070,'~1h from airport.'),
    ],
    photos=[('tokyo-shibuya','Shibuya crossing at night'),('tokyo-temple','Senso-ji temple lanterns'),('tokyo-city','Shinjuku neon lights')],
  ),

  # 2. KYOTO
  dict(
    info=dict(name='Kyoto Temple & Garden Trail', destination='Kyoto, Japan',
              start_date='2026-04-20', end_date='2026-04-23', budget=70000,
              notes='4-day Kyoto: Fushimi Inari, Arashiyama bamboo, Kinkaku-ji, Gion geisha district, Philosophers Path.'),
    places=[
      ('Fushimi Inari Taisha', 'Thousands of torii gates. Hike up for amazing views. Free, open 24h.', 34.9671, 135.7727),
      ('Arashiyama Bamboo Grove', 'Iconic bamboo forest. Best early morning.', 35.0170, 135.6715),
      ('Kinkaku-ji Golden Pavilion', 'Gold-leaf temple reflected in pond. Y500 entry.', 35.0394, 135.7292),
      ('Gion District', 'Traditional geisha district. Walk Hanamikoji Street at dusk.', 35.0037, 135.7760),
      ('Philosophers Path', '2km canal walk lined with cherry trees. Free.', 35.0271, 135.7937),
      ('Nijo Castle', 'Shogun castle with nightingale floors. Y1,030.', 35.0142, 135.7480),
    ],
    timetable=[
      ('2026-04-20','07:00','08:30','Arrive Kyoto by Shinkansen from Tokyo','Kyoto Station','Nozomi bullet train ~2h15m. Y13,870.',13870),
      ('2026-04-20','09:00','12:00','Fushimi Inari Taisha','Fushimi','Hike through thousands of torii gates. Free.',0),
      ('2026-04-20','12:30','13:30','Lunch: Inari sushi near Fushimi','Fushimi','Fox-shaped inari sushi. Y800.',800),
      ('2026-04-20','14:00','17:00','Gion District stroll','Gion','Walk Hanamikoji Street. Free.',0),
      ('2026-04-20','18:00','20:00','Dinner: Kaiseki at Gion Karyo','Gion','Traditional multi-course dinner. Y4,000.',4000),
      ('2026-04-21','07:30','09:00','Arashiyama Bamboo Grove (early)','Arashiyama','Go early to beat crowds. Free.',0),
      ('2026-04-21','09:30','11:00','Tenryu-ji Zen Garden','Arashiyama','UNESCO garden. Y500.',500),
      ('2026-04-21','13:30','15:30','Kinkaku-ji Golden Pavilion','Kinkaku-ji','Entry Y500.',500),
      ('2026-04-21','16:00','17:30','Nijo Castle','Nijo','Nightingale floors. Y1,030.',1030),
      ('2026-04-22','08:00','10:00','Philosophers Path walk','Higashiyama','2km cherry canal walk. Free.',0),
      ('2026-04-22','15:00','17:00','Kiyomizu-dera Temple','Higashiyama','Wooden stage temple. Y500.',500),
      ('2026-04-23','09:00','11:00','Nishiki Market food tour','Downtown','Kyotos kitchen. Y1,000.',1000),
    ],
    activities=[
      ('Day 1','Fushimi Inari full trail hike',0),
      ('Day 1','Spot geisha in Gion at dusk',0),
      ('Day 2','Arashiyama bamboo at sunrise',0),
      ('Day 2','Kinkaku-ji golden reflection photo',500),
      ('Day 3','Philosophers Path walk',0),
      ('Day 4','Nishiki Market food tour',1000),
    ],
    bookings=[
      ('Hotel','Kyoto Granvia Hotel','2026-04-20','2026-04-23','',12000,'3 nights inside Kyoto Station.'),
      ('Flight','Shinkansen Tokyo to Kyoto Nozomi','2026-04-20','2026-04-20','',13870,'~2h15m. Book via JR Pass.'),
    ],
    photos=[('kyoto-inari','Fushimi Inari torii gates red'),('kyoto-bamboo','Arashiyama bamboo grove'),('kyoto-kinkaku','Kinkaku-ji golden reflection')],
  ),

  # 3. OSAKA
  dict(
    info=dict(name='Osaka Food & Culture Weekend', destination='Osaka, Japan',
              start_date='2026-05-01', end_date='2026-05-03', budget=35000,
              notes='3-day budget Osaka: Dotonbori, Osaka Castle, Shinsekai, street food paradise. Eat everything!'),
    places=[
      ('Dotonbori', 'Neon-lit canal street. Try takoyaki, okonomiyaki, ramen.', 34.6687, 135.5013),
      ('Osaka Castle', 'Iconic castle with park. Y600 entry.', 34.6873, 135.5262),
      ('Shinsekai', 'Retro 1930s neighborhood. Try kushikatsu.', 34.6519, 135.5063),
      ('Kuromon Ichiba Market', 'Osakas kitchen. 170+ food stalls.', 34.6685, 135.5076),
      ('Shinsaibashi Shopping', 'Long covered shopping arcade.', 34.6720, 135.5002),
    ],
    timetable=[
      ('2026-05-01','09:00','10:00','Arrive Osaka from Kyoto (JR Y570)','Osaka Station','15min train.',570),
      ('2026-05-01','10:30','12:30','Osaka Castle & Park','Osaka Castle','Free park, Y600 museum.',600),
      ('2026-05-01','13:00','14:00','Lunch: Takoyaki at Dotonbori','Dotonbori','Octopus balls. Y600.',600),
      ('2026-05-01','14:00','17:00','Dotonbori & Shinsaibashi','Dotonbori','Walk canal, see Glico man.',1000),
      ('2026-05-01','18:00','20:00','Dinner: Kushikatsu at Shinsekai','Shinsekai','Fried skewers. Y1,500.',1500),
      ('2026-05-02','09:00','11:00','Kuromon Market breakfast','Namba','Fresh seafood. Y1,200.',1200),
      ('2026-05-02','19:00','21:00','Dinner: Okonomiyaki at Mizuno','Dotonbori','Osaka-style savory pancake. Y1,300.',1300),
      ('2026-05-03','09:00','10:00','Namba Parks rooftop garden','Namba','Free rooftop garden.',0),
    ],
    activities=[
      ('Day 1','Osaka Castle museum',600),
      ('Day 1','Glico man photo at Dotonbori',0),
      ('Day 1','Shinsekai kushikatsu dinner',1500),
      ('Day 2','Kuromon market breakfast',1200),
    ],
    bookings=[
      ('Hotel','Cross Hotel Osaka','2026-05-01','2026-05-03','',6000,'2 nights. Near Dotonbori.'),
    ],
    photos=[('osaka-dotonbori','Dotonbori neon canal at night'),('osaka-food','Osaka takoyaki street food'),('osaka-castle','Osaka castle cherry blossom')],
  ),

  # 4. HOKKAIDO SNOW
  dict(
    info=dict(name='Hokkaido Snow & Ski Adventure', destination='Sapporo & Niseko, Hokkaido, Japan',
              start_date='2026-12-15', end_date='2026-12-19', budget=120000,
              notes='5-day winter Hokkaido: Niseko skiing, crab dinner, Noboribetsu hot springs, Sapporo snow.'),
    places=[
      ('Odori Park Sapporo', 'Snow Festival venue in Feb. Beautiful in Dec.', 43.0605, 141.3544),
      ('Niseko Ski Resort', 'World-class powder snow skiing.', 42.8041, 140.6875),
      ('Noboribetsu Onsen', 'Famous hot spring town. Hell Valley free to visit.', 42.4818, 141.1045),
      ('Susukino Entertainment', 'Sapporo nightlife. Famous for Hokkaido crab restaurants.', 43.0544, 141.3534),
      ('Jigokudani Hell Valley', 'Volcanic hot spring valley. Free entry.', 42.4856, 141.1042),
    ],
    timetable=[
      ('2026-12-15','08:00','10:00','Fly Tokyo → Sapporo New Chitose','Haneda','JAL/ANA ~1h30m.',18000),
      ('2026-12-15','11:00','12:00','Airport Express to Sapporo','New Chitose','JR Rapid ~37min. Y1,150.',1150),
      ('2026-12-15','13:00','15:00','Odori Park & TV Tower','Odori Park','Snow park, tower Y700.',700),
      ('2026-12-15','18:00','20:00','Dinner: Genghis Khan BBQ','Susukino','Hokkaido lamb BBQ. Y2,500.',2500),
      ('2026-12-16','08:00','10:00','Bus to Niseko ski resort','Sapporo','Highway bus ~3h. Y2,500.',2500),
      ('2026-12-16','10:30','16:00','Skiing at Niseko Grand Hirafu','Niseko','Full day. Ski pass Y7,000 + rental Y5,000.',12000),
      ('2026-12-17','13:00','16:00','Bus: Niseko to Noboribetsu','Niseko','~3h bus.',2500),
      ('2026-12-17','17:00','19:00','Jigokudani Hell Valley walk','Noboribetsu','Volcanic valley. Free.',0),
      ('2026-12-17','19:00','21:00','Hokkaido crab dinner','Noboribetsu','Crab kaiseki Y4,000.',4000),
      ('2026-12-18','12:00','14:00','Crab lunch at Nijo Market','Sapporo','Fresh crab, uni. Y3,000.',3000),
      ('2026-12-18','14:00','17:00','Sapporo Beer Museum','Sapporo','Free museum, tasting Y500.',500),
      ('2026-12-19','13:00','15:00','Return flight to Tokyo','New Chitose','.',18000),
    ],
    activities=[
      ('Day 1','Odori Park snow walk',0),
      ('Day 2','Full day skiing Niseko',12000),
      ('Day 3','Jigokudani Hell Valley',0),
      ('Day 4','Hokkaido crab at Nijo Market',3000),
    ],
    bookings=[
      ('Hotel','JR Tower Hotel Nikko Sapporo','2026-12-15','2026-12-16','',15000,'1 night Sapporo.'),
      ('Hotel','Niseko Alpine Apartments','2026-12-16','2026-12-17','',18000,'Ski-in/ski-out with outdoor onsen.'),
      ('Hotel','Noboribetsu Grand Hotel','2026-12-17','2026-12-18','',12000,'1 night. Famous onsen hotel.'),
      ('Flight','Haneda to Sapporo JAL','2026-12-15','2026-12-15','',18000,'Book early.'),
    ],
    photos=[('hokkaido-ski','Hokkaido powder snow skiing'),('hokkaido-snow','Sapporo winter snow park'),('hokkaido-onsen','Noboribetsu hell valley steam')],
  ),

  # 5. HIROSHIMA
  dict(
    info=dict(name='Hiroshima & Miyajima Peace Trip', destination='Hiroshima & Miyajima, Japan',
              start_date='2026-05-10', end_date='2026-05-11', budget=20000,
              notes='2-day: Peace Memorial Museum, A-Bomb Dome, Miyajima floating torii, Itsukushima Shrine, fresh oysters.'),
    places=[
      ('Peace Memorial Park', 'Hiroshima Peace Park and A-Bomb Dome. Free park, Y200 museum.', 34.3955, 132.4533),
      ('A-Bomb Dome Genbaku', 'UNESCO World Heritage ruin. Free.', 34.3954, 132.4533),
      ('Miyajima Island Itsukushima', 'Famous floating torii gate. 10min ferry.', 34.2956, 132.3197),
      ('Itsukushima Shrine', 'Built on water, stunning at high tide. Y300.', 34.2957, 132.3202),
      ('Hiroshima Okonomiyaki Village', 'Hiroshima-style layered okonomiyaki.',  34.3853, 132.4553),
    ],
    timetable=[
      ('2026-05-10','08:00','10:00','Arrive Hiroshima by Shinkansen','Hiroshima Station','From Osaka ~45min. Y5,720.',5720),
      ('2026-05-10','10:30','13:00','Peace Memorial Museum & A-Bomb Dome','Peace Park','Museum Y200. Allow 2-3h.',200),
      ('2026-05-10','13:30','14:30','Lunch: Hiroshima Okonomiyaki','Okonomi-mura','Y1,000.',1000),
      ('2026-05-10','18:00','20:00','Dinner: Oysters at Kakifune Kanawa','Hiroshima','Floating oyster restaurant. Y3,000.',3000),
      ('2026-05-11','08:30','08:30','Ferry to Miyajima','Miyajimaguchi','10min ferry.',180),
      ('2026-05-11','09:00','12:00','Miyajima: torii gate & shrine','Miyajima','Free-roaming deer, shrine Y300.',300),
      ('2026-05-11','12:00','13:00','Lunch: Oyster BBQ on street','Miyajima','Grilled oysters. Y1,500.',1500),
      ('2026-05-11','13:30','15:30','Hike Mt. Misen','Miyajima','Cable car Y1,000 return.',1000),
    ],
    activities=[
      ('Day 1','Peace Memorial Museum',200),
      ('Day 1','Hiroshima oyster dinner',3000),
      ('Day 2','Miyajima floating torii photo',0),
      ('Day 2','Mt. Misen cable car hike',1000),
    ],
    bookings=[
      ('Hotel','Hiroshima Washington Hotel','2026-05-10','2026-05-11','',7000,'1 night. Near Peace Park.'),
    ],
    photos=[('hiroshima-dome','A-Bomb Dome river reflection'),('hiroshima-torii','Miyajima floating torii at sunset')],
  ),

  # 6. OKINAWA
  dict(
    info=dict(name='Okinawa Beach Escape', destination='Okinawa, Japan',
              start_date='2026-06-01', end_date='2026-06-05', budget=90000,
              notes='5-day Okinawa: Emerald beaches, Churaumi Aquarium, Ryukyu castle ruins, snorkeling, tropical food.'),
    places=[
      ('Churaumi Aquarium', 'World-class aquarium with whale shark tank. Y2,180.', 26.6942, 127.8777),
      ('Katsuren Castle Ruins', 'UNESCO Ryukyu Kingdom castle. Ocean views. Free.', 26.3230, 127.8699),
      ('Emerald Beach', 'Crystal clear blue water near Churaumi. Free.', 26.6958, 127.8780),
      ('Kokusai Street Naha', 'International Street shopping and food hub.', 26.2172, 127.6857),
      ('Cape Manzamo', 'Elephant rock cliff over East China Sea. Free.', 26.5077, 127.8553),
      ('Shuri Castle', 'Ryukyu Kingdom palace. UNESCO. Y400.', 26.2169, 127.7197),
    ],
    timetable=[
      ('2026-06-01','09:00','11:30','Fly Tokyo to Naha Airport','Haneda','~2h30m. Y12,000.',12000),
      ('2026-06-01','12:00','14:00','Kokusai Street lunch & explore','Kokusai Street','Okinawa soba, blue seal ice cream. Y1,500.',1500),
      ('2026-06-01','15:00','17:00','Shuri Castle','Shuri','UNESCO. Y400.',400),
      ('2026-06-02','09:00','11:00','Cape Manzamo','Cape Manzamo','Elephant trunk rock. Free.',0),
      ('2026-06-02','11:30','14:00','Churaumi Aquarium','Motobu','Whale sharks! Y2,180.',2180),
      ('2026-06-02','14:30','17:00','Emerald Beach snorkeling','Emerald Beach','Rent snorkel Y500.',500),
      ('2026-06-03','09:00','16:00','Kouri Island bridge drive','Kouri Island','Heart-shaped rock beach.',500),
      ('2026-06-04','09:00','12:00','Katsuren Castle ruins','Katsuren','UNESCO. Free.',0),
      ('2026-06-04','13:00','17:00','Snorkeling at Onna beach','Onna Village','Coral reef. Y1,000.',1000),
      ('2026-06-05','13:00','15:30','Return flight Naha to Tokyo','Naha Airport','.',12000),
    ],
    activities=[
      ('Day 1','Shuri Castle Ryukyu Palace',400),
      ('Day 2','Churaumi Aquarium whale shark',2180),
      ('Day 2','Emerald Beach snorkeling',500),
      ('Day 3','Kouri Island heart rock beach',0),
      ('Day 4','Coral reef snorkeling',1000),
    ],
    bookings=[
      ('Hotel','ANA Intercontinental Manza Beach','2026-06-01','2026-06-05','',20000,'4 nights. Beachfront resort.'),
      ('Flight','Haneda to Naha ANA','2026-06-01','2026-06-01','',12000,'Book 2 months early.'),
    ],
    photos=[('okinawa-beach','Okinawa emerald crystal beach'),('okinawa-aquarium','Churaumi whale shark tank'),('okinawa-castle','Shuri Castle red gate Ryukyu')],
  ),

  # 7. NIKKO
  dict(
    info=dict(name='Nikko Day Trip from Tokyo', destination='Nikko, Tochigi, Japan',
              start_date='2026-04-25', end_date='2026-04-25', budget=8000,
              notes='1-day Nikko: Tosho-gu shrine, Kegon Falls, Lake Chuzenji. 2h from Tokyo.'),
    places=[
      ('Tosho-gu Shrine', 'Elaborate shrine with famous see-no-evil monkeys. Y1,300.', 36.7581, 139.5990),
      ('Kegon Falls', 'Stunning 97m waterfall. Elevator to base Y570.', 36.7534, 139.4966),
      ('Lake Chuzenji', 'Volcanic crater lake near Kegon Falls.', 36.7491, 139.4896),
      ('Shinkyo Sacred Bridge', 'Red lacquered bridge over Daiya River. Y300.', 36.7559, 139.6002),
    ],
    timetable=[
      ('2026-04-25','07:00','09:00','Tokyo Asakusa to Nikko (Tobu Line)','Asakusa Station','~2h. Y1,360.',1360),
      ('2026-04-25','09:30','10:00','Shinkyo Sacred Bridge','Nikko','Y300.',300),
      ('2026-04-25','10:00','12:30','Tosho-gu Shrine complex','Nikko','Y1,300.',1300),
      ('2026-04-25','12:30','13:30','Lunch: Nikko yuba cuisine','Nikko','Yuba soba Y1,200.',1200),
      ('2026-04-25','14:00','16:30','Kegon Falls & Lake Chuzenji','Chuzenji','Bus Y600, elevator Y570.',1170),
      ('2026-04-25','18:30','20:30','Return train to Tokyo','Nikko Station','Y1,360.',1360),
    ],
    activities=[
      ('Day 1','Tosho-gu monkey carvings',1300),
      ('Day 1','Kegon Falls elevator',570),
      ('Day 1','Lake Chuzenji walk',0),
    ],
    bookings=[],
    photos=[('nikko-shrine','Nikko Tosho-gu shrine gold ornate'),('nikko-falls','Kegon waterfall autumn colors')],
  ),

  # 8. KANAZAWA
  dict(
    info=dict(name='Kanazawa Samurai & Geisha Town', destination='Kanazawa, Ishikawa, Japan',
              start_date='2026-05-15', end_date='2026-05-17', budget=45000,
              notes='3-day Kanazawa: Kenroku-en garden, samurai & geisha districts, Omicho market, gold leaf crafts.'),
    places=[
      ('Kenroku-en Garden', 'One of Japan 3 Great Gardens. Y320.', 36.5613, 136.6617),
      ('Higashi Chaya Geisha District', 'Best preserved geisha district outside Kyoto.', 36.5716, 136.6666),
      ('Nagamachi Samurai District', 'Preserved samurai homes. Free to walk.', 36.5581, 136.6535),
      ('Omicho Market', 'Fresh seafood market. Free to browse.', 36.5689, 136.6594),
      ('21st Century Museum', 'Award-winning modern art. Y1,000.', 36.5596, 136.6564),
    ],
    timetable=[
      ('2026-05-15','10:00','12:30','Arrive Kanazawa by Shinkansen from Tokyo','Kanazawa Station','Hakutaka ~2h30m. Y14,120.',14120),
      ('2026-05-15','13:00','14:00','Lunch: Sushi at Omicho Market','Omicho','Crab, snow crab, nodoguro. Y2,500.',2500),
      ('2026-05-15','14:30','17:00','Kenroku-en Garden','Kenroku-en','Y320.',320),
      ('2026-05-15','19:30','21:00','Dinner: Kaisendon seafood bowl','Kanazawa','Y2,000.',2000),
      ('2026-05-16','09:00','11:00','Higashi Chaya Geisha District','Higashi Chaya','Morning walk. Free.',0),
      ('2026-05-16','11:00','12:30','Gold leaf workshop','Kanazawa','Y1,500.',1500),
      ('2026-05-16','14:30','16:30','Nagamachi Samurai District','Nagamachi','Museum Y550.',550),
      ('2026-05-16','17:00','19:00','21st Century Museum','City Center','Y1,000.',1000),
      ('2026-05-17','12:00','14:30','Return Shinkansen to Tokyo','Kanazawa Station','Y14,120.',14120),
    ],
    activities=[
      ('Day 1','Kenroku-en garden walk',320),
      ('Day 1','Omicho Market seafood lunch',2500),
      ('Day 2','Gold leaf craft workshop',1500),
      ('Day 2','Nagamachi samurai district',550),
    ],
    bookings=[
      ('Hotel','ANA Holiday Inn Kanazawa Sky','2026-05-15','2026-05-17','',9000,'2 nights. Near station.'),
    ],
    photos=[('kanazawa-garden','Kenroku-en garden snow lantern'),('kanazawa-geisha','Higashi chaya geisha street'),('kanazawa-gold','Kanazawa gold leaf workshop')],
  ),

  # 9. NARA
  dict(
    info=dict(name='Nara Deer & Great Buddha', destination='Nara, Japan',
              start_date='2026-04-26', end_date='2026-04-26', budget=6000,
              notes='1-day Nara from Osaka or Kyoto: free-roaming deer, Todai-ji giant Buddha, Kasuga Shrine, Naramachi old town.'),
    places=[
      ('Nara Deer Park', 'Free-roaming sacred deer. Buy deer crackers to feed them. Free park.', 34.6851, 135.8399),
      ('Todai-ji Temple', 'Worlds largest bronze Buddha statue. Y600.', 34.6888, 135.8398),
      ('Kasuga Taisha Shrine', 'Ancient shrine with stone lanterns. Y500 inner shrine.', 34.6814, 135.8481),
      ('Naramachi Old Town', 'Traditional merchant district. Free to walk.', 34.6773, 135.8326),
    ],
    timetable=[
      ('2026-04-26','08:30','09:30','Train to Nara from Kyoto or Osaka','Station','~45min.',720),
      ('2026-04-26','09:30','11:30','Nara Deer Park & Todai-ji Temple','Nara Park','Feed deer, see Great Buddha. Y600.',600),
      ('2026-04-26','11:30','13:00','Kasuga Taisha Shrine walk','Kasuga Shrine','Stone lanterns. Y500.',500),
      ('2026-04-26','13:00','14:00','Lunch: Kakinoha sushi','Naramachi','Persimmon leaf sushi. Y1,200.',1200),
      ('2026-04-26','14:00','16:00','Naramachi Old Town','Naramachi','Free charming streets.',0),
      ('2026-04-26','17:00','18:30','Return train','Nara Station','.',720),
    ],
    activities=[
      ('Day 1','Feed deer crackers',200),
      ('Day 1','See Great Buddha Todai-ji',600),
      ('Day 1','Kasuga stone lanterns',500),
    ],
    bookings=[],
    photos=[('nara-deer','Nara deer park Great Buddha'),('nara-temple','Nara feeding deer crackers shrine')],
  ),

  # 10. HAKONE
  dict(
    info=dict(name='Hakone Mt. Fuji View & Ryokan', destination='Hakone, Kanagawa, Japan',
              start_date='2026-04-28', end_date='2026-04-29', budget=30000,
              notes='2-day Hakone: Mt. Fuji views, Lake Ashi cruise, Open Air Museum, Owakudani volcano, luxury ryokan onsen.'),
    places=[
      ('Lake Ashi', 'Volcanic crater lake with Mt. Fuji views. Pirate ship cruise Y1,200.', 35.1999, 139.0207),
      ('Owakudani Volcanic Valley', 'Active volcano. Black eggs add 7 years to life! Y1,000 ropeway.', 35.2422, 139.0211),
      ('Hakone Open Air Museum', 'Outdoor sculpture museum. Y1,600.', 35.2527, 139.0458),
      ('Hakone Shrine', 'Red torii gate in Lake Ashi. Free.', 35.1979, 139.0218),
    ],
    timetable=[
      ('2026-04-28','08:00','09:30','Shinjuku to Hakone by Romance Car','Shinjuku Station','Scenic express Y2,470.',2470),
      ('2026-04-28','10:00','12:00','Hakone Open Air Museum','Hakone','Y1,600.',1600),
      ('2026-04-28','14:00','15:30','Owakudani Ropeway & Volcano','Owakudani','Black eggs. Y1,000.',1000),
      ('2026-04-28','16:00','17:00','Lake Ashi Pirate Ship Cruise','Lake Ashi','Mt. Fuji views. Y1,200.',1200),
      ('2026-04-28','17:30','21:00','Ryokan check-in, onsen & kaiseki dinner','Hakone','Traditional inn. Yukata robes.',15000),
      ('2026-04-29','06:30','08:00','Morning outdoor onsen at dawn','Ryokan','Private rotenburo.',0),
      ('2026-04-29','10:00','11:30','Hakone Shrine torii in lake','Lake Ashi','Morning light.',0),
      ('2026-04-29','13:00','15:00','Return to Tokyo Romance Car','Hakone-Yumoto','Y2,470.',2470),
    ],
    activities=[
      ('Day 1','Owakudani black egg experience',300),
      ('Day 1','Lake Ashi pirate cruise',1200),
      ('Day 1','Ryokan kaiseki dinner',0),
      ('Day 2','Dawn outdoor onsen',0),
      ('Day 2','Hakone Shrine torii photo',0),
    ],
    bookings=[
      ('Hotel','Hakone Kowakien Ryokan','2026-04-28','2026-04-29','',15000,'Traditional ryokan. Kaiseki dinner included.'),
    ],
    photos=[('hakone-fuji','Mt Fuji reflection Lake Ashi'),('hakone-onsen','Hakone outdoor onsen dawn mountain')],
  ),

  # 11. SAPPORO
  dict(
    info=dict(name='Sapporo Beer & Culture Weekend', destination='Sapporo, Hokkaido, Japan',
              start_date='2026-11-20', end_date='2026-11-22', budget=40000,
              notes='3-day Sapporo: Beer Museum, Miso Ramen Alley, Odori Park, Tanukikoji shopping, first winter snow.'),
    places=[
      ('Sapporo Beer Museum', 'Free museum. Historic red brick building. Tasting Y200.', 43.0699, 141.3604),
      ('Susukino District', 'Nightlife, ramen, crab restaurants.', 43.0544, 141.3534),
      ('Odori Park', '1.5km park through city center.', 43.0605, 141.3544),
      ('Tanukikoji Arcade', 'Covered 7-block shopping street.', 43.0579, 141.3510),
      ('Nijo Market', 'Fresh seafood. Try uni, crab, salmon roe.', 43.0627, 141.3551),
    ],
    timetable=[
      ('2026-11-20','09:00','11:30','Fly Tokyo to Sapporo New Chitose','Haneda','~1h30m. Y15,000.',15000),
      ('2026-11-20','13:30','14:30','Lunch: Sapporo Miso Ramen','Susukino','Famous ramen alley. Y1,000.',1000),
      ('2026-11-20','15:00','17:00','Sapporo Beer Museum','East Sapporo','Free. Tasting Y500.',500),
      ('2026-11-20','18:00','20:00','Dinner: Genghis Khan BBQ','Beer Garden','Hokkaido lamb. Y3,000.',3000),
      ('2026-11-21','09:00','10:00','Nijo Market seafood breakfast','Nijo Market','Uni bowl, salmon roe. Y2,500.',2500),
      ('2026-11-21','10:30','12:30','Odori Park & TV Tower','Odori','Tower Y700. First snow.',700),
      ('2026-11-21','14:00','17:00','Tanukikoji shopping','City Center','Hokkaido cheese and chocolate. Y3,000.',3000),
      ('2026-11-21','19:00','21:00','Dinner: Hokkaido crab','Susukino','Snow crab kaiseki. Y5,000.',5000),
      ('2026-11-22','11:00','13:00','Return flight to Tokyo','New Chitose','.',15000),
    ],
    activities=[
      ('Day 1','Beer Museum tasting',500),
      ('Day 1','Genghis Khan BBQ dinner',3000),
      ('Day 2','Nijo Market seafood breakfast',2500),
      ('Day 3','Maruyama Park morning',0),
    ],
    bookings=[
      ('Hotel','Dormy Inn Sapporo','2026-11-20','2026-11-22','',7000,'2 nights. Includes onsen.'),
      ('Flight','Haneda to New Chitose ANA','2026-11-20','2026-11-20','',15000,'Book early.'),
    ],
    photos=[('sapporo-beer','Sapporo beer garden red brick building'),('sapporo-snow','Sapporo Odori park winter snow')],
  ),

  # 12. NAGASAKI
  dict(
    info=dict(name='Nagasaki History & Chinatown', destination='Nagasaki, Kyushu, Japan',
              start_date='2026-06-10', end_date='2026-06-12', budget=30000,
              notes='3-day Nagasaki: Peace Park, Glover Garden, Dejima Dutch settlement, Chinatown, Mt. Inasa night view.'),
    places=[
      ('Nagasaki Peace Park', 'Atomic bomb memorial, Statue of Peace. Free.', 32.7748, 129.8652),
      ('Glover Garden', 'Former Western merchant estates, city views. Y620.', 32.7361, 129.8718),
      ('Dejima Dutch Settlement', 'Reconstructed Dutch trading post. Y520.', 32.7459, 129.8726),
      ('Nagasaki Chinatown', 'Japan oldest Chinatown.', 32.7440, 129.8706),
      ('Mt. Inasa Observation Deck', 'One of Japan top 3 night views. Ropeway Y720.', 32.7607, 129.8565),
    ],
    timetable=[
      ('2026-06-10','10:00','12:30','Arrive Nagasaki by limited express from Fukuoka','Hakata Station','Kamome ~2h. Y4,940.',4940),
      ('2026-06-10','13:00','14:00','Lunch: Champon noodles','Nagasaki','Creamy seafood noodles. Y700.',700),
      ('2026-06-10','14:30','16:30','Peace Park & Atomic Bomb Museum','Peace Park','Museum Y200.',200),
      ('2026-06-10','17:00','19:00','Glover Garden','Glover Garden','Harbor views. Y620.',620),
      ('2026-06-10','20:00','22:00','Mt. Inasa night view','Mt. Inasa','Top 3 night views. Ropeway Y720.',720),
      ('2026-06-11','09:00','11:00','Dejima Dutch settlement','Dejima','Y520.',520),
      ('2026-06-11','11:30','13:00','Nagasaki Chinatown','Chinatown','Kakuni manju pork bun. Y800.',800),
      ('2026-06-12','12:00','14:00','Return to Fukuoka','Nagasaki Station','.',4940),
    ],
    activities=[
      ('Day 1','Peace Park reflection',0),
      ('Day 1','Mt. Inasa night panorama',720),
      ('Day 2','Dejima Dutch island',520),
      ('Day 3','Spectacles Bridge photo',0),
    ],
    bookings=[
      ('Hotel','ANA Crowne Plaza Nagasaki','2026-06-10','2026-06-12','',9000,'2 nights. Near Glover Garden.'),
    ],
    photos=[('nagasaki-harbor','Nagasaki harbor night view panorama'),('nagasaki-peace','Nagasaki peace park memorial statue')],
  ),

  # 13. BEPPU
  dict(
    info=dict(name='Beppu Hell Hot Springs', destination='Beppu, Oita, Kyushu, Japan',
              start_date='2026-06-15', end_date='2026-06-16', budget=22000,
              notes='2-day Beppu: 8 Hells onsen tour, geothermal steam cooking, sand bath, hot spring soaking.'),
    places=[
      ('Umi Jigoku Sea Hell', 'Cobalt blue boiling spring. Most beautiful of the 8 hells. Y400.', 33.2924, 131.4990),
      ('Chinoike Jigoku Blood Pond', 'Blood-red iron spring. Dramatic. Y400.', 33.2832, 131.4884),
      ('Takegawara Sand Bath', 'Historic 1879 sand bath. Buried in hot sand. Y1,500.', 33.2784, 131.4999),
      ('Hyotan Onsen', 'Award-winning public onsen. Multiple baths. Y800.', 33.2906, 131.4999),
    ],
    timetable=[
      ('2026-06-15','10:00','12:00','Arrive Beppu from Fukuoka (Sonic Express)','Hakata','~2h. Y5,140.',5140),
      ('2026-06-15','12:30','13:30','Lunch: Toriten chicken tempura','Beppu City','Oita specialty. Y900.',900),
      ('2026-06-15','14:00','17:00','8 Hells tour (Jigoku Meguri)','Kannawa','All-day pass Y2,200.',2200),
      ('2026-06-15','17:30','19:00','Steam cooking at Jigoku Mushi','Kannawa','Cook with geothermal steam. Y700.',700),
      ('2026-06-15','19:30','21:00','Hyotan Onsen soak','Kannawa','Multiple baths. Y800.',800),
      ('2026-06-16','08:00','09:30','Takegawara Sand Bath','Beppu Beach','Buried in hot sand. Y1,500.',1500),
      ('2026-06-16','15:00','17:00','Return to Fukuoka','Beppu Station','.',5140),
    ],
    activities=[
      ('Day 1','8 Hells all-day tour',2200),
      ('Day 1','Geothermal steam cooking',700),
      ('Day 1','Hyotan Onsen evening soak',800),
      ('Day 2','Historic sand bath',1500),
    ],
    bookings=[
      ('Hotel','Beppu Kamenoi Hotel','2026-06-15','2026-06-16','',8000,'Famous onsen hotel. Multiple baths.'),
    ],
    photos=[('beppu-hell','Beppu blood pond red onsen hell'),('beppu-steam','Beppu street steam kannawa district')],
  ),

  # 14. YAKUSHIMA
  dict(
    info=dict(name='Yakushima Ancient Forest Trek', destination='Yakushima Island, Kagoshima, Japan',
              start_date='2026-07-01', end_date='2026-07-04', budget=55000,
              notes='4-day Yakushima: World Heritage ancient cedar forests, Jomon Sugi 7200-year-old tree hike, sea turtles, moss forests.'),
    places=[
      ('Jomon Sugi Ancient Cedar', 'Worlds oldest cedar, 7,200 years old. 10h round trip hike.', 30.3546, 130.5404),
      ('Shiratani Unsuikyo Ravine', 'Moss forest that inspired Princess Mononoke. 3h hike. Y500.', 30.3843, 130.5188),
      ('Nagata Inakahama Beach', 'Most important sea turtle nesting beach. Best June-July.', 30.4609, 130.4455),
      ('Yakusugi Land', 'Ancient cedar trees 1000+ years old. Y500.', 30.3667, 130.5399),
      ('Hirauchi Kaichukan Onsen', 'Tidal onsen that disappears at high tide. Free.', 30.2856, 130.5551),
    ],
    timetable=[
      ('2026-07-01','08:00','10:00','Fly Kagoshima to Yakushima Airport','Kagoshima','30min propeller plane. Y12,000.',12000),
      ('2026-07-01','13:00','16:00','Shiratani Unsuikyo Ravine moss forest','Shiratani','3h hike. Y500.',500),
      ('2026-07-01','20:00','22:00','Sea turtle night watching','Nagata Beach','Guided tour. Y1,000.',1000),
      ('2026-07-02','04:00','18:00','Jomon Sugi full day hike 10h','Yakushima Forest','22km round trip. Leave 4am!',2000),
      ('2026-07-02','19:00','21:00','Onsen recovery at Onoaida','Onoaida','Public onsen Y200.',200),
      ('2026-07-03','09:00','11:00','Yakusugi Land walk','Yakusugi Land','1000-year cedars. Y500.',500),
      ('2026-07-03','13:00','15:00','Hirauchi tidal onsen at low tide','South Coast','Natural rock pool. Free.',0),
      ('2026-07-04','09:00','11:00','Senpiro Falls','Central Yakushima','100m jungle waterfall. Free.',0),
      ('2026-07-04','14:00','16:00','Return flight to Kagoshima','Yakushima Airport','.',12000),
    ],
    activities=[
      ('Day 1','Shiratani moss forest hike',500),
      ('Day 1','Sea turtle night watching',1000),
      ('Day 2','Jomon Sugi 10h full hike',0),
      ('Day 3','Tidal onsen at low tide',0),
    ],
    bookings=[
      ('Hotel','Yakushima Green Hotel','2026-07-01','2026-07-04','',9000,'3 nights. Forest views.'),
      ('Flight','Kagoshima to Yakushima JAC','2026-07-01','2026-07-01','',12000,'Small propeller plane.'),
    ],
    photos=[('yakushima-moss','Yakushima ancient moss forest green'),('yakushima-cedar','Jomon sugi giant cedar ancient tree')],
  ),

  # 15. SENDAI
  dict(
    info=dict(name='Sendai & Matsushima Bay', destination='Sendai & Matsushima, Miyagi, Japan',
              start_date='2026-05-20', end_date='2026-05-21', budget=20000,
              notes='2-day Sendai: Matsushima Bay (Japan 3 Views), Zuihoden mausoleum, beef tongue (gyutan) dinner.'),
    places=[
      ('Matsushima Bay', 'One of Japan 3 scenic views. 250 pine-covered islands. Free.', 38.3706, 141.0734),
      ('Zuihoden Mausoleum', 'Ornate mausoleum of one-eyed samurai Date Masamune. Y570.', 38.2484, 140.8724),
      ('Matsushima Godaido Temple', 'Vermilion temple on island, reached by bridge. Free.', 38.3693, 141.0755),
      ('Gyutan Beef Tongue Street', 'Sendai famous beef tongue restaurants near station.', 38.2599, 140.8834),
    ],
    timetable=[
      ('2026-05-20','08:00','10:00','Tokyo to Sendai by Hayabusa Shinkansen','Tokyo Station','~1h40m. Y11,410.',11410),
      ('2026-05-20','10:30','12:30','Matsushima Bay cruise & temples','Matsushima','Ferry cruise Y1,500.',1500),
      ('2026-05-20','12:30','13:30','Lunch: Kakidon oyster bowl','Matsushima','Famous oysters. Y1,500.',1500),
      ('2026-05-20','16:30','17:30','Zuihoden Mausoleum','Sendai Hills','Y570.',570),
      ('2026-05-20','19:00','21:00','Dinner: Gyutan beef tongue at Rikyu','Sendai Station','Set meal Y2,000.',2000),
      ('2026-05-21','09:00','10:00','Sendai morning market','Sendai','Local produce. Y500.',500),
      ('2026-05-21','13:00','15:00','Shinkansen back to Tokyo','Sendai Station','Y11,410.',11410),
    ],
    activities=[
      ('Day 1','Matsushima Bay island cruise',1500),
      ('Day 1','Zuihoden mausoleum visit',570),
      ('Day 1','Gyutan beef tongue dinner',2000),
    ],
    bookings=[
      ('Hotel','Sendai Excel Hotel Tokyu','2026-05-20','2026-05-21','',7000,'1 night. Near station.'),
    ],
    photos=[('sendai-matsushima','Matsushima bay pine island scenic'),('sendai-gyutan','Sendai beef tongue gyutan set meal')],
  ),

  # 16. KAMAKURA
  dict(
    info=dict(name='Kamakura Great Buddha Day Trip', destination='Kamakura, Kanagawa, Japan',
              start_date='2026-04-27', end_date='2026-04-27', budget=5000,
              notes='1-day Kamakura: Great Buddha, Tsurugaoka Hachimangu, Hasedera cave temple, shirasu whitebait lunch.'),
    places=[
      ('Kotoku-in Great Buddha', '13m tall outdoor bronze Buddha. Y300. Can enter inside!', 35.3167, 139.5353),
      ('Tsurugaoka Hachimangu', 'Main Kamakura shrine. 1.8km approach. Free.', 35.3257, 139.5564),
      ('Hasedera Temple', 'Cave with goddess statues, sea view garden. Y400.', 35.3182, 139.5340),
      ('Yuigahama Beach', 'Kamakura city beach. Free.', 35.3039, 139.5479),
    ],
    timetable=[
      ('2026-04-27','08:00','09:00','Tokyo Shinjuku to Kamakura (JR)','Shinjuku Station','~1h. Y940.',940),
      ('2026-04-27','09:30','10:30','Tsurugaoka Hachimangu Shrine','Kamakura Station','Free.',0),
      ('2026-04-27','10:30','12:00','Kotoku-in Great Buddha','Hase','Y300.',300),
      ('2026-04-27','12:00','13:30','Hasedera Temple','Hase','Y400.',400),
      ('2026-04-27','13:30','14:30','Lunch: Shirasu whitebait bowl','Near Hase','Kamakura specialty. Y1,200.',1200),
      ('2026-04-27','15:00','16:00','Yuigahama Beach stroll','Beach','Free.',0),
      ('2026-04-27','16:30','18:00','Return to Tokyo','Kamakura Station','Y940.',940),
    ],
    activities=[
      ('Day 1','Great Buddha photo',300),
      ('Day 1','Hasedera cave temple',400),
      ('Day 1','Shirasu lunch',1200),
    ],
    bookings=[],
    photos=[('kamakura-buddha','Kamakura Great Buddha daibutsu'),('kamakura-temple','Kamakura Hasedera sea view garden')],
  ),

  # 17. TAKAYAMA
  dict(
    info=dict(name='Takayama Hidden Old Town', destination='Takayama, Gifu, Japan',
              start_date='2026-05-22', end_date='2026-05-24', budget=50000,
              notes='3-day Takayama: preserved Edo-era streets, morning markets, sake breweries, Shirakawa-go thatched villages.'),
    places=[
      ('Sanmachi Suji Old Town', 'Best preserved Edo-era merchant town in Japan. Free.', 36.1433, 137.2521),
      ('Jinya Morning Market', 'Farmers market by river. Free.', 36.1412, 137.2488),
      ('Hida Folk Village', 'Open-air museum of thatched farmhouses. Y700.', 36.1554, 137.2274),
      ('Shirakawa-go Village', 'UNESCO thatched gassho-zukuri farmhouses. 50min bus.', 36.2571, 136.9073),
      ('Takayama Jinya', 'Only surviving Edo-era government building. Y440.', 36.1397, 137.2487),
    ],
    timetable=[
      ('2026-05-22','09:00','12:30','Arrive Takayama by Limited Express from Nagoya','Nagoya Station','~2h30m. Y6,680.',6680),
      ('2026-05-22','13:00','14:00','Lunch: Takayama ramen & dango','Old Town','Soy ramen Y900 + sweet dango.',1100),
      ('2026-05-22','14:30','17:00','Sanmachi Suji Old Town','Old Town','Sake breweries, craft shops. Free.',2000),
      ('2026-05-22','17:00','18:00','Sake tasting at local kura','Old Town','3 samples Y500.',500),
      ('2026-05-22','19:00','21:00','Dinner: Hida wagyu beef','Takayama','Top-grade wagyu steak Y4,000.',4000),
      ('2026-05-23','07:00','08:30','Morning market (Jinya-mae)','By Jinya','Fresh vegetables, pickles. Y500.',500),
      ('2026-05-23','09:00','11:30','Hida Folk Village','West Takayama','25 thatched farmhouses. Y700.',700),
      ('2026-05-23','13:00','17:00','Day trip to Shirakawa-go','Shirakawa-go','Bus Y2,600. UNESCO villages.',2600),
      ('2026-05-24','11:00','13:30','Return Limited Express to Nagoya','Takayama Station','Y6,680.',6680),
    ],
    activities=[
      ('Day 1','Sanmachi sake brewery tasting',500),
      ('Day 1','Hida wagyu beef dinner',4000),
      ('Day 2','Morning market at dawn',500),
      ('Day 2','Shirakawa-go UNESCO villages',2600),
    ],
    bookings=[
      ('Hotel','Oyado Koto No Yume Ryokan','2026-05-22','2026-05-24','',14000,'2 nights. Traditional ryokan.'),
    ],
    photos=[('takayama-town','Takayama old town sake breweries'),('takayama-shirakawa','Shirakawa-go thatched village snow')],
  ),

  # 18. FUKUOKA
  dict(
    info=dict(name='Fukuoka Ramen & Street Food', destination='Fukuoka, Kyushu, Japan',
              start_date='2026-06-20', end_date='2026-06-21', budget=18000,
              notes='2-day Fukuoka: Hakata tonkotsu ramen, Canal City, Ohori Park, Nakasu yatai street stalls, Dazaifu shrine.'),
    places=[
      ('Nakasu Yatai Stalls', 'Open-air food stall street over river. Night only.', 33.5897, 130.4013),
      ('Canal City Hakata', 'Huge shopping complex with indoor canal.', 33.5892, 130.4121),
      ('Ohori Park', 'Large lake park in city center. Free.', 33.5893, 130.3813),
      ('Dazaifu Tenmangu Shrine', 'Famous shrine for students. 40min train. Free.', 33.5206, 130.6997),
    ],
    timetable=[
      ('2026-06-20','10:00','11:00','Arrive Fukuoka Hakata by Shinkansen','Hakata Station','.',8000),
      ('2026-06-20','11:30','13:00','Lunch: Hakata tonkotsu ramen at Ichiran','Hakata','Solo ramen booth. Y980.',980),
      ('2026-06-20','13:30','15:30','Canal City Hakata','Tenjin','Free to browse.',1000),
      ('2026-06-20','16:00','17:30','Ohori Park afternoon walk','Ohori Park','Rowboat Y600.',600),
      ('2026-06-20','19:00','22:00','Nakasu Yatai street stall dinner','Nakasu Island','River stalls. Y2,500.',2500),
      ('2026-06-21','10:00','12:30','Dazaifu Tenmangu Shrine','Dazaifu','Train Y420. Shrine free.',840),
      ('2026-06-21','13:00','14:00','Lunch: Mentaiko cuisine','Hakata','Spicy cod roe on everything. Y1,200.',1200),
    ],
    activities=[
      ('Day 1','Hakata tonkotsu ramen',980),
      ('Day 1','Nakasu yatai night stalls',2500),
      ('Day 2','Dazaifu exam luck shrine',0),
      ('Day 2','Mentaiko cod roe lunch',1200),
    ],
    bookings=[
      ('Hotel','Dormy Inn Hakata Gion','2026-06-20','2026-06-21','',6000,'1 night. Includes onsen.'),
    ],
    photos=[('fukuoka-yatai','Fukuoka nakasu yatai night street stalls'),('fukuoka-ramen','Hakata tonkotsu ramen rich broth bowl')],
  ),

  # 19. ISE
  dict(
    info=dict(name='Ise Grand Shrine Pilgrimage', destination='Ise, Mie, Japan',
              start_date='2026-06-25', end_date='2026-06-26', budget=25000,
              notes='2-day Ise: Japan most sacred Shinto shrine, Okage Yokocho, Futamigaura wedded rocks, Ago Bay pearl diving.'),
    places=[
      ('Ise Jingu Inner Shrine Naiku', 'Japan most sacred shrine. Rebuilt every 20 years. Free.', 34.4551, 136.7257),
      ('Ise Jingu Outer Shrine Geku', 'Second main shrine. Free.', 34.4881, 136.7073),
      ('Okage Yokocho Street', 'Historic Edo-style shopping street near Naiku.', 34.4553, 136.7280),
      ('Futamigaura Wedded Rocks', 'Two sacred rocks joined by rope. Free.', 34.5008, 136.7854),
      ('Ago Bay Pearl Farm', 'Mikimoto Pearl Island. Y1,650.', 34.3180, 136.8357),
    ],
    timetable=[
      ('2026-06-25','09:00','11:00','Arrive Ise by Kintetsu Express from Osaka','Ise-shi Station','~90min. Y2,900.',2900),
      ('2026-06-25','11:00','12:00','Ise Jingu Outer Shrine Geku','Geku','Start at Outer Shrine by tradition. Free.',0),
      ('2026-06-25','12:30','13:30','Lunch: Ise udon at Okage Yokocho','Okage Yokocho','Thick soft udon. Y700.',700),
      ('2026-06-25','14:00','16:00','Ise Jingu Inner Shrine Naiku','Naiku','Most sacred shrine. Free.',0),
      ('2026-06-25','16:30','17:30','Okage Yokocho shopping','Naiku area','Akafuku mochi rice cake. Y1,000.',1000),
      ('2026-06-26','08:00','09:00','Futamigaura Wedded Rocks at sunrise','Futami','Best at sunrise. Free.',0),
      ('2026-06-26','10:00','12:30','Mikimoto Pearl Island Toba','Toba City','Ama pearl divers demo. Y1,650.',1650),
      ('2026-06-26','13:00','14:00','Lunch: Lobster & seafood at Toba','Toba','Lobster sashimi Y2,500.',2500),
      ('2026-06-26','15:30','17:30','Return to Osaka or Nagoya','Ise-shi Station','Kintetsu express.',2900),
    ],
    activities=[
      ('Day 1','Ise Grand Shrine prayer',0),
      ('Day 1','Akafuku mochi tasting',300),
      ('Day 2','Wedded rocks at sunrise',0),
      ('Day 2','Pearl diving demonstration',1650),
    ],
    bookings=[
      ('Hotel','Hoshidekan Traditional Inn','2026-06-25','2026-06-26','',9000,'100-year-old inn near Naiku.'),
    ],
    photos=[('ise-shrine','Ise Grand Shrine torii gate forest'),('ise-rocks','Futami wedded rocks sunrise Mie Japan')],
  ),

  # 20. AOMORI
  dict(
    info=dict(name='Aomori Nebuta Festival & Tohoku Nature', destination='Aomori, Tohoku, Japan',
              start_date='2026-08-01', end_date='2026-08-03', budget=35000,
              notes='3-day Aomori: World-famous Nebuta Festival giant lantern floats, Oirase Gorge, Lake Towada, Hirosaki Castle.'),
    places=[
      ('Aomori Nebuta Festival', 'Annual August festival with giant illuminated floats.', 40.8246, 140.7404),
      ('Lake Towada', 'Pristine caldera lake. Free.', 40.4716, 140.8905),
      ('Oirase Gorge', '14km forest gorge with waterfalls. Free.', 40.5094, 140.9390),
      ('Hirosaki Castle', 'Beautiful castle with 2,600 cherry trees. Y310.', 40.6036, 140.4633),
      ('Aomori Gyosai Fish Market', 'Fresh seafood. Morning only.', 40.8237, 140.7529),
    ],
    timetable=[
      ('2026-08-01','09:00','11:30','Tokyo to Aomori by Hayabusa Shinkansen','Tokyo Station','~3h10m. Y17,150.',17150),
      ('2026-08-01','12:00','13:00','Lunch: Aomori seafood at Gyosai Center','Aomori Port','Scallop, uni, tuna. Y2,000.',2000),
      ('2026-08-01','14:00','17:00','Hirosaki Castle & Apple Park','Hirosaki','JR 35min. Castle Y310.',980),
      ('2026-08-01','19:00','22:00','Nebuta Festival parade watching','Aomori City','Giant floats, taiko drums. Y1,000 bleacher.',1000),
      ('2026-08-02','08:00','10:00','Bus to Lake Towada','Aomori Station','JR Bus ~2h30m. Y1,780.',1780),
      ('2026-08-02','10:30','14:30','Oirase Gorge hike','Oirase','14km, 14 waterfalls. Free.',0),
      ('2026-08-02','15:00','17:00','Lake Towada cruise','Lake Towada','50min cruise. Y1,400.',1400),
      ('2026-08-02','18:00','21:00','Return + Nebuta Festival Day 2','Aomori','Y1,000 bleacher.',1000),
      ('2026-08-03','09:00','10:00','Aomori fish market breakfast','Aomori Port','Sashimi breakfast. Y1,500.',1500),
      ('2026-08-03','11:00','14:00','Sannai-Maruyama Jomon site','Aomori','5,000 year old UNESCO site. Y410.',410),
      ('2026-08-03','16:00','19:00','Return Shinkansen to Tokyo','Aomori Station','Y17,150.',17150),
    ],
    activities=[
      ('Day 1','Nebuta Festival float parade',1000),
      ('Day 1','Hirosaki Castle apple orchards',310),
      ('Day 2','Oirase Gorge full walk',0),
      ('Day 2','Lake Towada crystal cruise',1400),
      ('Day 3','Jomon UNESCO site',410),
    ],
    bookings=[
      ('Hotel','JR East Hotel Mets Aomori','2026-08-01','2026-08-03','',8000,'2 nights. Near station.'),
      ('Flight','Shinkansen Tokyo to Aomori Hayabusa','2026-08-01','2026-08-01','',17150,'Book early, festival season.'),
    ],
    photos=[('aomori-nebuta','Aomori nebuta festival giant illuminated floats'),('aomori-gorge','Oirase gorge waterfall autumn forest'),('aomori-lake','Lake Towada caldera crystal blue water')],
  ),

]

# ── Create all trips ───────────────────────────────────────────────────────────
created = []
for td in trips_data:
    info = td['info']
    trip = Trip.objects.create(owner=user, is_shared=True, **info)
    created.append(trip)
    print(f'\nTrip {trip.pk}: {trip.name}')

    for name, notes, lat, lng in td.get('places', []):
        TripPlace.objects.create(trip=trip, name=name, notes=notes, lat=lat, lng=lng)

    for row in td.get('timetable', []):
        d, st, et, title, loc, notes, cost = row
        TripTimetable.objects.create(
            trip=trip, date=d, start_time=st,
            end_time=et if et else None,
            title=title, location=loc, notes=notes, cost=cost,
        )

    for day, activity, cost in td.get('activities', []):
        TripActivity.objects.create(trip=trip, day=day, activity=activity, cost=cost)

    for btype, name, ci, co, conf, price, notes in td.get('bookings', []):
        TripBooking.objects.create(
            trip=trip, type=btype, name=name,
            check_in=ci, check_out=co,
            confirmation_no=conf, price=price, notes=notes,
        )

    for seed, caption in td.get('photos', []):
        print(f'  Downloading: {caption}')
        data = download_photo(seed)
        if data:
            photo = TripPhoto(trip=trip, uploaded_by=user, caption=caption)
            photo.image.save(f'{seed}.jpg', ContentFile(data), save=True)
            print(f'  Saved: {caption}')
        time.sleep(0.3)

print(f'\nDone! Created {len(created)} trips.')
print(f'Places:     {TripPlace.objects.filter(trip__in=created).count()}')
print(f'Timetable:  {TripTimetable.objects.filter(trip__in=created).count()}')
print(f'Activities: {TripActivity.objects.filter(trip__in=created).count()}')
print(f'Bookings:   {TripBooking.objects.filter(trip__in=created).count()}')
print(f'Photos:     {TripPhoto.objects.filter(trip__in=created).count()}')
