#!/usr/bin/env python3
"""Works Town Episode 1 — Elizabeth (Holden). Script written from the Episode 1 plan (A £10 ticket, three generations) and checked against FACTS.md.
Each chapter opens on a year (a brass tally tag is hung for it, and the narrator says the year) and ends on the plan's question.
Output: audio/lines.json (for the AI33 narrator) and script.md. Entry: id, chapter, spoken text (numbers as words, "Garna" for Kaurna), caption lines.
Quote cards (Q) are silent: the exact words of a sourced document on screen; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian, AI33 Pro / ElevenLabs)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open: London, 1958 → 20 October 2017 ──
L('hook', 'h01', "In nineteen fifty-eight, South Australia opened an office in London. Its officers handed out leaflets for a new town on the other side of the world.",
  "In 1958, South Australia opened an office in London.", "Its officers handed out leaflets", "for a new town on the other side of the world.")
L('hook', 'h02', "The leaflets showed the houses you could live in. Brick, with a front fence and a garden.",
  "The leaflets showed the houses you could live in.", "Brick, with a front fence and a garden.")
L('hook', 'h03', "And to get there, an adult paid ten pounds.", "And to get there, an adult paid £10.")
L('hook', 'h04', "Thousands of British families said yes. The town was named after their Queen. And right next door, General Motors-Holden's built a car factory.",
  "Thousands of British families said yes.", "The town was named after their Queen.", "And right next door, General Motors-Holden's built a car factory.")
L('hook', 'h05', "On the twentieth of October, twenty seventeen, the last car came off that line. A red Commodore. Nine hundred and forty-five people clocked off for the last time.",
  "On 20 October 2017, the last car came off that line.", "A red Commodore.", "945 people clocked off for the last time.")
L('hook', 'h06', "This is the story of what ten pounds bought, over three generations. Every photograph is real, and every one is labelled with its place and its year.",
  "This is the story of what £10 bought, over three generations.", "Every photograph is real,", "and every one is labelled with its place and its year.")
L('hook', 'h06b', "This is Elizabeth.", "This is Elizabeth.")
L('hook', 'h07', "This is Works Town.", "This is Works Town.")   # plays over the title sequence, 1.2 s in, as the tag lands

# ── Before · the plains ──
L('plains', 'p01', "Before. The plains.", "Before · The plains")
L('plains', 'p02', "This is Garna Country. For thousands of years the Garna people have lived on these plains, between the hills and the sea, north of where Adelaide stands today.",
  "This is Kaurna Country. For thousands of years", "the Kaurna people have lived on these plains,", "between the hills and the sea,", "north of where Adelaide stands today.")
L('plains', 'p03', "After the colony of South Australia was founded in eighteen thirty-six, the plains were fenced into farms. Wheat and sheep, and small towns like Salisbury on the road north to Gawler.",
  "After the colony of South Australia was founded in 1836,", "the plains were fenced into farms.", "Wheat and sheep, and small towns like Salisbury", "on the road north to Gawler.")
L('plains', 'p04', "In the nineteen-fifties the South Australian Housing Trust bought about three thousand acres of that farmland, near Salisbury. Building began in nineteen fifty-four.",
  "In the 1950s the South Australian Housing Trust", "bought about 3,000 acres of that farmland, near Salisbury.", "Building began in 1954.")
L('plains', 'p05', "Open paddocks, seventeen miles from the city. Why build a town here?",
  "Open paddocks, 17 miles from the city.", "Why build a town here?")

# ── 1955 · A town named for a Queen ──
L('c55', 'q01', "Nineteen fifty-five. A town named for a Queen.", "1955 · A town named for a Queen")
L('c55', 'q02', "Thomas Playford was the Premier of South Australia. He wanted the state to make things, not only grow them. Factories need workers, and workers need homes.",
  "Thomas Playford was the Premier of South Australia.", "He wanted the state to make things, not only grow them.", "Factories need workers, and workers need homes.")
L('c55', 'q03', "On the sixteenth of November, nineteen fifty-five, Playford opened the new town. It was named Elizabeth, after the young Queen, Elizabeth the Second.",
  "On 16 November 1955, Playford opened the new town.", "It was named Elizabeth,", "after the young Queen, Elizabeth II.")
L('c55', 'q04', "The next day, the first family got their key. The Pinnegars, at ten Bubner Street.",
  "The next day, the first family got their key.", "The Pinnegars, at 10 Bubner Street.")
L('c55', 'q05', "The name was chosen with care. It was meant to give the place a British feel, and to draw British migrants.",
  "The name was chosen with care.", "It was meant to give the place a British feel,", "and to draw British migrants.")
L('c55', 'q06', "The Trust's sign stood out on the bare ground. Sites for housing, commerce and industry. Roads, power, water and sewer.",
  "The Trust's sign stood out on the bare ground.", "Sites for housing, commerce and industry.", "Roads, power, water and sewer.")
L('c55', 'q07', "A town built from nothing, with a British name. Who would come to live in it?",
  "A town built from nothing, with a British name.", "Who would come to live in it?")

# ── 1958 · The £10 passage ──
L('c58', 'f01', "Nineteen fifty-eight. The ten-pound passage.", "1958 · The £10 passage")
L('c58', 'f02', "After the war, Australia wanted more people, and Britons most of all. Under the assisted passage scheme, an adult paid ten pounds towards the voyage. The government paid the rest, and younger children travelled free.",
  "After the war, Australia wanted more people,", "and Britons most of all.", "Under the assisted passage scheme,", "an adult paid £10 towards the voyage.", "The government paid the rest,", "and younger children travelled free.")
L('c58', 'f03', "In nineteen fifty-eight South Australia House opened in London. Its officers handed out leaflets on Elizabeth's house types to people thinking of going.",
  "In 1958 South Australia House opened in London.", "Its officers handed out leaflets on Elizabeth's house types", "to people thinking of going.")
L('c58', 'f04', "Then came about a month at sea. Through the Suez Canal, across the Indian Ocean, and into Adelaide's Outer Harbour.",
  "Then came about a month at sea.", "Through the Suez Canal, across the Indian Ocean,", "and into Adelaide's Outer Harbour.")
L('c58', 'f05', "Many families spent their first weeks in a migrant hostel, in rows of curved iron Nissen huts. One of those hostels, at Pennington, later put up a plaque for a family who came in nineteen sixty-six. The Gillards. Their daughter Julia became Prime Minister.",
  "Many families spent their first weeks in a migrant hostel,", "in rows of curved iron Nissen huts.", "One of those hostels, at Pennington, later put up a plaque", "for a family who came in 1966. The Gillards.", "Their daughter Julia became Prime Minister.")
L('c58', 'f06', "Then came the house. From nineteen fifty-seven to nineteen sixty-five, the Trust built about a thousand houses a year in Elizabeth. In nineteen fifty-eight a brick house cost about three and a half thousand pounds. Some were for rent.",
  "Then came the house.", "From 1957 to 1965, the Trust built", "about 1,000 houses a year in Elizabeth.", "In 1958 a brick house cost about £3,500.", "Some were for rent.")
L('c58', 'f07', "Many of the men laying the bricks were migrants themselves. Jack Bilsborough, from Emsworth in Hampshire. Frank Brown, from Fulham in London.",
  "Many of the men laying the bricks were migrants themselves.", "Jack Bilsborough, from Emsworth in Hampshire.", "Frank Brown, from Fulham in London.")
Q('c58', 'qa', 7.5, q=['At Elizabeth, 17 miles north of Adelaide,', 'the State Housing Trust is building a new city', 'that will become the State\'s second largest', 'within 10 years.'],
  who='Department of Immigration', role='PHOTO CAPTION, 1958', src='NAA: A12111, 1/1958/10/2')
L('c58', 'f08', "It got there sooner. By nineteen sixty, Elizabeth was already the second-biggest town in South Australia.",
  "It got there sooner.", "By 1960, Elizabeth was already", "the second-biggest town in South Australia.")
L('c58', 'f09', "The families had their houses. So where would the fathers work?",
  "The families had their houses.", "So where would the fathers work?")

# ── 1958–1965 · The factory next door ──
L('fac', 'g01', "Nineteen fifty-eight. The factory next door.", "1958–1965 · The factory next door")
L('fac', 'g02', "General Motors-Holden's had built cars at Woodville, in Adelaide's west, for years. It needed room to grow, and there was land beside the new town.",
  "General Motors-Holden's had built cars at Woodville,", "in Adelaide's west, for years.", "It needed room to grow,", "and there was land beside the new town.")
L('fac', 'g03', "In May nineteen fifty-eight, Holden poured its first concrete at Elizabeth. The body hardware plant came first, from nineteen fifty-nine. A body assembly plant followed in nineteen sixty-two.",
  "In May 1958, Holden poured its first concrete at Elizabeth.", "The body hardware plant came first, from 1959.", "A body assembly plant followed in 1962.")
L('fac', 'g04', "In nineteen sixty-three the Queen herself toured the plant, in the town that carried her name.",
  "In 1963 the Queen herself toured the plant,", "in the town that carried her name.")
L('fac', 'g05', "And in January nineteen sixty-five, general assembly opened. The first complete cars built at Elizabeth were HD Holdens.",
  "And in January 1965, general assembly opened.", "The first complete cars built at Elizabeth", "were HD Holdens.")
L('fac', 'g06', "The new cars left by rail, driven straight on to South Australian Railways wagons inside the plant.",
  "The new cars left by rail,", "driven straight on to South Australian Railways wagons", "inside the plant.")
L('fac', 'g07', "Holden was at its biggest. In nineteen sixty-four it employed twenty-three thousand, nine hundred and fourteen people across Australia.",
  "Holden was at its biggest.", "In 1964 it employed 23,914 people across Australia.")
L('fac', 'g08', "And Elizabeth had grown to about forty thousand people. One newspaper counted thirty-five per cent of them as English.",
  "And Elizabeth had grown to about 40,000 people.", "One newspaper counted 35 per cent of them as English.")
L('fac', 'g09', "A town of new arrivals, working at the plant next door. What about their children?",
  "A town of new arrivals, working at the plant next door.", "What about their children?")

# ── 1962 · The children ──
L('kids', 'k01', "Nineteen sixty-two. The children.", "1962 · The children")
L('kids', 'k02', "On the seventh of December, nineteen sixty-one, a family from Glasgow left Scotland on assisted passage. They arrived on the twenty-first of January, nineteen sixty-two, and settled in Elizabeth.",
  "On 7 December 1961, a family from Glasgow", "left Scotland on assisted passage.", "They arrived on 21 January 1962,", "and settled in Elizabeth.")
L('kids', 'k03', "Their son James was born a Swan. He grew up to take his stepfather's surname, and became Jimmy Barnes, one of the best-known rock singers in Australia.",
  "Their son James was born a Swan.", "He grew up to take his stepfather's surname,", "and became Jimmy Barnes,", "one of the best-known rock singers in Australia.")
L('kids', 'k04', "He was one of thousands of children growing up in those new streets. Schools opened almost as fast as the houses. Elizabeth North's school had two hundred and ninety pupils on its first day.",
  "He was one of thousands of children", "growing up in those new streets.", "Schools opened almost as fast as the houses.", "Elizabeth North's school had 290 pupils on its first day.")
L('kids', 'k05', "The town had a pub called the Rose and Crown, built in the Old English style. British migrants ran a repertory theatre.",
  "The town had a pub called the Rose and Crown,", "built in the Old English style.", "British migrants ran a repertory theatre.")
L('kids', 'k06', "And they ran the town. In nineteen sixty-six, nine members of Elizabeth City Council had come from Britain.",
  "And they ran the town.", "In 1966, nine members of Elizabeth City Council", "had come from Britain.")
L('kids', 'k07', "In nineteen sixty-eight, the government photographed some of the British migrants at work in the Holden plant. Colin Stenton. Basil Thornton. Len Hill. Jack Slater.",
  "In 1968, the government photographed some of the British migrants", "at work in the Holden plant.", "Colin Stenton. Basil Thornton. Len Hill. Jack Slater.")
L('kids', 'k08', "The plant was busy and the town was young. How long could it last?",
  "The plant was busy and the town was young.", "How long could it last?")

# ── 1985 · Last plant standing ──
L('c85', 'l01', "Nineteen eighty-five. Last plant standing.", "1985 · Last plant standing")
L('c85', 'l02', "By nineteen eighty-five the Elizabeth plant covered a hundred and twenty-three hectares. Four thousand four hundred people worked there, and it built more than two hundred vehicles a day.",
  "By 1985 the Elizabeth plant covered 123 hectares.", "4,400 people worked there,", "and it built more than 200 vehicles a day.")
L('c85', 'l03', "But Holden was shrinking around it. Its Sydney plant at Pagewood had closed in nineteen eighty. In the mid-nineteen-eighties it closed Acacia Ridge, in Brisbane, and its old Adelaide plant at Woodville. Dandenong, in Victoria, went later.",
  "But Holden was shrinking around it.", "Its Sydney plant at Pagewood had closed in 1980.", "In the mid-1980s it closed Acacia Ridge, in Brisbane,", "and its old Adelaide plant at Woodville.", "Dandenong, in Victoria, went later.")
L('c85', 'l04', "Holden had once put cars together in several states. In the end, Elizabeth was the last assembly plant standing.",
  "Holden had once put cars together in several states.", "In the end, Elizabeth was the last assembly plant standing.")
L('c85', 'l05', "Up the gulf at Whyalla, the shipyard had already closed in nineteen seventy-eight. Elizabeth kept building.",
  "Up the gulf at Whyalla, the shipyard had already closed in 1978.", "Elizabeth kept building.")
L('c85', 'l06', "But what was it making now?", "But what was it making now?")

# ── 2005 · The best year ──
L('c05', 'b01', "Two thousand and five. The best year.", "2005 · The best year")
L('c05', 'b02', "The Commodore. In two thousand and five, Holden built one hundred and fifty-three thousand and twenty-six VZ Commodores.",
  "The Commodore.", "In 2005, Holden built 153,026 VZ Commodores.")
L('c05', 'b03', "Sixty thousand, five hundred and eighteen cars went overseas that year.",
  "60,518 cars went overseas that year.")
L('c05', 'b04', "It was the plant's best year. Then why stop?", "It was the plant's best year.", "Then why stop?")

# ── 2013 · The announcement ──
L('c13', 'd01', "Twenty thirteen. The announcement.", "2013 · The announcement")
L('c13', 'd02', "In May twenty thirteen, Ford said it would stop making cars in Australia. That left Holden and Toyota.",
  "In May 2013, Ford said it would stop making cars in Australia.", "That left Holden and Toyota.")
L('c13', 'd03', "On the eleventh of December, General Motors said Holden would stop manufacturing in Australia by twenty seventeen. Two thousand nine hundred jobs. One thousand six hundred of them at Elizabeth.",
  "On 11 December, General Motors said Holden would stop", "manufacturing in Australia by 2017.", "2,900 jobs. 1,600 of them at Elizabeth.")
L('c13', 'd04', "Why did it happen? People still argue about it. Here is the evidence, side by side.",
  "Why did it happen? People still argue about it.", "Here is the evidence, side by side.")
L('c13', 'd05', "Over the previous eleven years, Holden had received about one point eight billion dollars in federal assistance.",
  "Over the previous 11 years, Holden had received", "about $1.8 billion in federal assistance.")
L('c13', 'd06', "General Motors pointed to the strong Australian dollar, the high cost of building cars here, and a small home market.",
  "General Motors pointed to the strong Australian dollar,", "the high cost of building cars here,", "and a small home market.")
L('c13', 'd07', "The Productivity Commission was already reviewing help for car makers. Its interim report was due nine days later, on the twentieth of December.",
  "The Productivity Commission was already", "reviewing help for car makers.", "Its interim report was due nine days later,", "on 20 December.")
L('c13', 'd08', "In February twenty fourteen, Toyota said it would close too.",
  "In February 2014, Toyota said it would close too.")
L('c13', 'd09', "The federal government, the company and the unions have each been blamed. The dates and the figures are on the screen. Weigh them yourself.",
  "The federal government, the company and the unions", "have each been blamed.", "The dates and the figures are on the screen.", "Weigh them yourself.")
L('c13', 'd10', "So what happens on the last day?", "So what happens on the last day?")

# ── 2017 · The last shift ──
L('c17', 'e01', "Twenty seventeen. The last shift.", "2017 · The last shift")
L('c17', 'e02', "The plant did not wind down quietly. In August twenty seventeen, ninety-eight per cent of its cars came off the line right the first time. That was the best score of any General Motors plant.",
  "The plant did not wind down quietly.", "In August 2017, 98% of its cars came off the line", "right the first time.", "That was the best score of any General Motors plant.")
L('c17', 'e03', "On Friday the twentieth of October, the last car came down the line. A red VF two Commodore, an SS-V Redline.",
  "On Friday 20 October, the last car came down the line.", "A red VF II Commodore, an SS-V Redline.")
L('c17', 'e04', "Nine hundred and forty-five workers were there on the final day. The media were kept outside the gates.",
  "945 workers were there on the final day.", "The media were kept outside the gates.")
L('c17', 'e05', "Sixty-nine years after the first Holden, Australia stopped building them. And the factory at Elizabeth, the one built next to a new town, went quiet.",
  "69 years after the first Holden, Australia stopped building them.", "And the factory at Elizabeth,", "the one built next to a new town, went quiet.")
L('c17', 'e06', "And the site?", "And the site?")

# ── Now · Parcels ──
L('now', 'n01', "Now. Parcels.", "Now · Parcels")
L('now', 'n02', "In twenty seventeen the Pelligra Group bought the site and named it Lionsgate Business Park. Former Holden workers run a heritage centre there, the Holden Manufacturing Heritage Centre.",
  "In 2017 the Pelligra Group bought the site", "and named it Lionsgate Business Park.", "Former Holden workers run a heritage centre there,", "the Holden Manufacturing Heritage Centre.")
L('now', 'n03', "In October twenty twenty-five, Australia Post said it would build a parcel hub on the old factory site. Work began in July twenty twenty-six.",
  "In October 2025, Australia Post said it would build", "a parcel hub on the old factory site.", "Work began in July 2026.")
L('now', 'n04', "About five hundred million dollars. Eighty-three thousand square metres, and up to four hundred thousand parcels a day. It's due to open in late twenty twenty-eight.",
  "About $500 million. 83,000 square metres,", "and up to 400,000 parcels a day.", "It's due to open in late 2028.")
L('now', 'n05', "The site will work again. Just not making cars.", "The site will work again. Just not making cars.")
L('now', 'n06', "Elizabeth is a living town, and a working one. But work is harder to find. In June twenty twenty-six, unemployment in the City of Playford, the council area Elizabeth sits in, was nine point six per cent. A year earlier it was eight point two.",
  "Elizabeth is a living town, and a working one.", "But work is harder to find.", "In June 2026, unemployment in the City of Playford,", "the council area Elizabeth sits in, was 9.6%.", "A year earlier it was 8.2%.")
L('now', 'n07', "So what did ten pounds buy? A passage. A brick house with a garden. A job next door, for sixty years. And for the grandchildren, a town that's still theirs, waiting to see what the new work brings.",
  "So what did £10 buy? A passage.", "A brick house with a garden.", "A job next door, for sixty years.", "And for the grandchildren, a town that's still theirs,", "waiting to see what the new work brings.")
L('now', 'n08', "Did your family come to Elizabeth for ten pounds? Tell us which ship, and which year, in the comments.",
  "Did your family come to Elizabeth for £10?", "Tell us which ship, and which year, in the comments.")
L('now', 'n09', "Next time on Works Town: Wittenoom.", "Next time on Works Town: Wittenoom.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V if sp else '', text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · London, 1958', 'plains': 'Before · The plains', 'c55': '1955 · A town named for a Queen', 'c58': '1958 · The £10 passage',
         'fac': '1958–1965 · The factory next door', 'kids': '1962 · The children', 'c85': '1985 · Last plant standing', 'c05': '2005 · The best year',
         'c13': '2013 · The announcement', 'c17': '2017 · The last shift', 'now': 'Now · Parcels'}
out, last = ['# What Happened to Elizabeth? The £10 Town Holden Built — script', '',
             'Works Town, Episode 1. Follows the Episode 1 plan: a £10 ticket, three generations. Each chapter opens on a year and ends on a question. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* “{" ".join(c["q"])}” — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _ in C))
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
