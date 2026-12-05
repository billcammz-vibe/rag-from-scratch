# Generation check: qwen3:4b-instruct

| Check | Result |
|---|---|
| Unanswerable: correctly said it does not know | 10 of 10 |
| Answerable: a labelled chunk was among the sources | 43 of 44 |
| Answerable: gave an answer | 44 of 44 |
| ...of those, refused although a labelled chunk was there | 0 of 43 |
| Answers with at least one real citation | 44 of 44 |
| Answers citing a source number that does not exist | 0 of 44 |
| Answers citing a labelled chunk | 43 of 44 |
| Median seconds per question | 12.3 |

## Unanswerable questions

**u01 How much did China's Tiangong space station cost to build?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u02 What was Yuri Gagarin's shoe size?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u03 What was Yuri Gagarin's blood type?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u04 How much did it cost to build Sputnik 1?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u05 What was Neil Armstrong's favourite food?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u06 What is the top driving speed of the Perseverance rover?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u07 What did Valentina Tereshkova eat during her spaceflight?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u08 Who painted the Mona Lisa?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u09 What is the capital of Australia?**  
Answer: I don't know based on the provided documents.  
Cited: none

**u10 How many people has SpaceX's Starship carried to Mars?**  
Answer: I don't know based on the provided documents.  
Cited: none

## Answerable questions

**q01 How big across was the first artificial satellite, Sputnik 1?**  
Expected: 58 cm (585 mm)  
Answer: The first artificial satellite, Sputnik 1, was 58 cm (23 in) in diameter. [1]  
Cited: sputnik-1#0000

**q02 What finally happened to the world's first artificial satellite?**  
Expected: Burned up on reentry on 4 January 1958  
Answer: The world's first artificial satellite, Sputnik 1, fell back into the atmosphere on 4 January 1958 due to aerodynamic drag after its three silver-zinc batteries became depleted [3].  
Cited: sputnik-1#0000

**q03 How long did the Vostok 1 flight last from launch to landing?**  
Expected: 108 minutes  
Answer: The Vostok 1 flight lasted 108 minutes from launch to landing [1].  
Cited: vostok-1#0000

**q04 Did the first man in space stay inside his capsule all the way to the ground?**  
Expected: No, he ejected and parachuted separately  
Answer: No, the first man in space did not stay inside his capsule all the way to the ground. Yuri Gagarin parachuted to the ground separately from his capsule after ejecting at 7 km (23,000 ft) altitude [1].  
Cited: vostok-1#0000

**q05 How did Yuri Gagarin die?**  
Expected: MiG-15 crash during a flight with Vladimir Seryogin  
Answer: Yuri Gagarin died when his MiG-15UTI crashed near the town of Kirzhach during a routine training flight, with the crash resulting from a combination of factors including outdated weather information, external fuel tanks left attached, and possibly a sudden maneuver or bird strike that led to a spin [1]. The investigation concluded that the aircraft entered a spin, either due to a bird strike or a sudden move to avoid another aircraft, and the crew lost consciousness, leading to the crash [4]. Another theory suggests that an open cabin air vent caused oxygen deprivation, leading the crew to execute a rapid dive that caused them to lose consciousness and crash [4].  
Cited: yuri-gagarin#0026, yuri-gagarin#0027

**q06 What were the first words Neil Armstrong said on stepping onto the Moon?**  
Expected: One small step...  
Answer: The first words Neil Armstrong said on stepping onto the Moon were, "That's one small step for [a] man, one giant leap for mankind." [1]  
Cited: neil-armstrong#0042

**q07 How much did the Apollo program cost?**  
Expected: $25.4 billion  
Answer: The Apollo program cost $25.4 billion or approximately $257 billion (2023) using improved cost analysis [1].  
Cited: apollo-program#0063

**q08 How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes?**  
Expected: 21.55 kg  
Answer: The Apollo 11 astronauts brought up 21.55 kilograms (47.5 lb) of lunar surface material in their sample boxes [1].  
Cited: apollo-11#0056

**q09 Which Apollo 11 crew member stayed in orbit while the other two walked on the Moon?**  
Expected: Michael Collins  
Answer: Michael Collins stayed in orbit while Neil Armstrong and Buzz Aldrin walked on the Moon [1][2][4].  
Cited: apollo-11#0001, apollo-13#0003, apollo-program#0000

**q10 What caused the explosion on Apollo 13?**  
Expected: Stirring oxygen tank ignited damaged wire insulation  
Answer: A routine stir of an oxygen tank ignited damaged wire insulation inside it, causing an explosion that vented the contents of both of the SM's oxygen tanks to space [1]. The board found that Swigert's activation of the Oxygen Tank 2 fan at the request of Mission Control caused an electric arc that set the tank on fire [2]. A 28-volt thermostat switch in an oxygen tank, which was supposed to have been replaced with a 65-volt version, led to the explosion [4].  
Cited: apollo-13#0000, apollo-13#0049, neil-armstrong#0051

**q11 How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module?**  
Expected: Improvised adapter ('the mailbox') for CM canisters  
Answer: The crew coped with carbon dioxide building up in their lifeboat module by improvising a solution using plastic covers ripped from procedure manuals, duct tape, and other available items on the spacecraft. NASA engineers referred to this device as "the mailbox," and the procedure for building it was read to the crew by CAPCOM Joseph Kerwin, after which Swigert and Haise constructed it, resulting in a drop in carbon dioxide levels [2].  
Cited: apollo-13#0033

**q12 Where did the debris from America's first space station end up when it fell?**  
Expected: Indian Ocean and Western Australia  
Answer: The debris from America's first space station, Skylab, landed in an almost unpopulated area, but specific locations are not detailed in the provided sources. However, one piece of debris was found at Stan Thornton's home in Esperance, Australia [3].  
Cited: skylab#0057

**q13 Which cargo spacecraft crashed into Mir and depressurised the Spektr module?**  
Expected: Progress M-34  
Answer: Progress M-34 crashed into Mir and depressurised the Spektr module [1]. This event occurred during the second test of the Progress manual docking system, TORU [4].  
Cited: mir#0071, mir#0054

**q14 Who holds the record for the longest single spaceflight, and how long was it?**  
Expected: Valeri Polyakov, 437 days  
Answer: Valeri Polyakov holds the record for the longest single spaceflight, which lasted 437 days [5].  
Cited: mir#0000

**q15 When did people first begin living on the International Space Station?**  
Expected: 2 November 2000, Expedition 1  
Answer: People first began living on the International Space Station in November 2000, when the first crew, Expedition 1, arrived aboard Soyuz TM-31 [5]. This followed the launch of the Zvezda module, which provided living quarters and life-support systems [5].  
Cited: international-space-station#0023

**q16 Where do short-term visitors to the ISS sleep?**  
Expected: Tethered sleeping bags on walls or in their spacecraft  
Answer: Short-term visitors to the ISS sleep in tethered sleeping bags attached to available wall space or inside their spacecraft. [1]  
Cited: international-space-station#0110

**q17 How many missions did the Space Shuttle fly in total?**  
Expected: 135  
Answer: The Space Shuttle flew a total of 135 missions [1][2].  
Cited: space-shuttle-program#0000, space-shuttle-program#0005

**q18 Why did the Space Shuttle Challenger break apart?**  
Expected: O-ring seal failure in a right SRB joint  
Answer: The Space Shuttle Challenger broke apart because the record-low temperatures on the morning of the launch had stiffened the rubber O-rings, reducing their ability to seal the joints [1]. Shortly after liftoff, the seals were breached, allowing hot pressurized gas from within the SRB to leak through the joint and burn through the aft attachment strut connecting it to the external tank, leading to the collapse of the external tank's internal structures and the rotation of the SRB, which propelled the shuttle stack into a direction where aerodynamic forces tore the orbiter apart [3].  
Cited: space-shuttle-challenger-disaster#0000, space-shuttle-challenger-disaster#0001

**q19 How did a famous physicist show on television why cold weather mattered in the Challenger accident?**  
Expected: Feynman put rubber in cold water  
Answer: Feynman demonstrated the loss of rubber's elasticity in cold temperatures using a glass of cold water and a piece of rubber during a televised hearing on February 11 [2].  
Cited: space-shuttle-challenger-disaster#0044

**q20 What damaged Columbia's wing during its final launch?**  
Expected: Insulating foam from the external tank  
Answer: A piece of foam separating from the external tank struck the leading edge of the orbiter's left wing during launch, puncturing one of the reinforced carbon-carbon (RCC) panels and damaging the wing [5]. This foam strike occurred moments after liftoff and caused the wing to be compromised [2].  
Cited: space-shuttle-columbia-disaster#0000, space-shuttle-program#0014

**q21 What message did the Voyager probes carry for any aliens who might find them?**  
Expected: Golden Record with pictures and sounds of Earth  
Answer: The Voyager probes carried a golden phonograph record containing pictures and sounds of Earth, symbolic directions on the cover for playing the record, and data detailing the location of Earth, intended as a combination time capsule and an interstellar message to any civilization that might recover them [1]. The record includes greetings from people such as the Secretary-General of the United Nations, sounds of whales, a baby crying, waves breaking, and a medley of music from different cultures and eras, along with greetings in 55 different languages, designed to portray the richness of life on Earth and stand as a testament to human creativity and the desire to connect with the cosmos [2].  
Cited: voyager-program#0026, voyager-1#0039

**q22 Which Voyager spacecraft took the Pale Blue Dot photograph, and when?**  
Expected: Voyager 1, 14 February 1990  
Answer: The Voyager 1 spacecraft took the Pale Blue Dot photograph on February 14, 1990 [1][2].  
Cited: voyager-program#0027, voyager-1#0017

**q23 When did Voyager 2 make its closest approach to Neptune?**  
Expected: August 25, 1989  
Answer: Voyager 2 made its closest approach to Neptune on August 25, 1989 [1].  
Cited: voyager-2#0018

**q24 When was the last signal from Pioneer 10 received?**  
Expected: January 23, 2003  
Answer: The last signal from Pioneer 10 was received on January 23, 2003 [1][2].  
Cited: pioneer-10#0001, pioneer-10#0019

**q25 What equipment failure limited how fast the Galileo Jupiter probe could send data home?**  
Expected: High-gain antenna failed to deploy  
Answer: The failure of the high-gain antenna to deploy limited how fast the Galileo Jupiter probe could send data home, so the low-gain antenna was used instead, limiting data transfer to slower bit rates [1].  
Cited: galileo-spacecraft#0013

**q26 Why was the Galileo spacecraft deliberately destroyed?**  
Expected: To avoid contaminating Jupiter's moons (Europa)  
Answer: The Galileo spacecraft was deliberately destroyed to prevent forward contamination of possible life on Jupiter's moon Europa [2]. This action was taken because of the risk that the spacecraft could introduce Earth-based microbes to Europa, which might harbor extraterrestrial life [1].  
Cited: galileo-spacecraft#0001, galileo-spacecraft#0031

**q27 On what date did the Huygens lander touch down on Titan?**  
Expected: 14 January 2005  
Answer: The Huygens lander touched down on Titan on January 14, 2005 [1].  
Cited: cassini-huygens#0043

**q28 How did the Cassini mission end?**  
Expected: Deliberately entered Saturn's atmosphere, 15 Sep 2017  
Answer: The Cassini mission ended when the spacecraft was deliberately directed into Saturn's upper atmosphere on September 15, 2017, to prevent any potential contamination of Saturn's moons [2]. This final phase, known as the Grand Finale, involved a series of close passes near Saturn's rings before the spacecraft burned up in the atmosphere [3].  
Cited: cassini-huygens#0001, cassini-huygens#0062

**q29 Whose remains are travelling aboard the New Horizons probe?**  
Expected: Clyde Tombaugh's ashes  
Answer: Clyde Tombaugh's ashes are aboard the spacecraft to commemorate his discovery of Pluto in 1930 [1].  
Cited: new-horizons#0009

**q30 Unlike earlier outer-planet missions, how is the Juno spacecraft powered?**  
Expected: Solar panels  
Answer: Unlike earlier outer-planet missions, which used radioisotope thermoelectric generators (RTG) for power, Juno is powered by solar panels [2]. This shift was made possible by advances in solar cell technology and the global shortage of plutonium-238, making solar panels economically preferable for use at Jupiter's distance from the Sun [2].  
Cited: juno-spacecraft#0031

**q31 How are Juno's electronics protected from Jupiter's radiation?**  
Expected: Titanium radiation vault  
Answer: Juno's electronics are protected from Jupiter's radiation by the Juno Radiation Vault, which has 1-centimeter-thick titanium walls that reduce incoming radiation by a factor of 800 [1]. This radiation shielding is designed to protect the spacecraft's electronics during its mission [2].  
Cited: juno-spacecraft#0011, skylab#0030

**q32 What was the first probe to successfully land on a comet, and how long did its battery last?**  
Expected: Philae; two days  
Answer: The first probe to successfully land on a comet was the Philae lander, which was part of the Rosetta mission [5]. Its battery power ran out two days after landing, which was well before much of the planned science objectives could be attempted [2].  
Cited: rosetta-spacecraft#0000, rosetta-spacecraft#0003

**q33 How fast was the Parker Solar Probe moving at its closest approach to the Sun in 2024?**  
Expected: 690,000 km/h (191 km/s)  
Answer: At its closest approach in 2024, the Parker Solar Probe was moving at a speed of 690,000 km/h (430,000 mph) or 191 km/s [1]. This speed is also stated as 0.064% the speed of light [1].  
Cited: parker-solar-probe#0000

**q34 What was wrong with the Hubble Space Telescope's mirror after launch?**  
Expected: Ground to wrong shape; spherical aberration  
Answer: The primary mirror had been polished to the wrong shape, with the outer perimeter too flat by about 2200 nanometers, introducing severe spherical aberration [1]. This flaw caused light reflecting off the edge of the mirror to focus at a different point than light reflecting off the center, resulting in images that were drastically lower in quality than expected [1].  
Cited: hubble-space-telescope#0030

**q35 How large is the primary mirror of the James Webb Space Telescope?**  
Expected: 6.5 m  
Answer: The primary mirror of the James Webb Space Telescope is 6.5 meters (21 feet) in diameter [1][2][4].  
Cited: james-webb-space-telescope#0010, james-webb-space-telescope#0003, james-webb-space-telescope#0001

**q36 Which rocket launched the James Webb Space Telescope?**  
Expected: Ariane 5  
Answer: The James Webb Space Telescope was launched on an Ariane 5 rocket [1].  
Cited: james-webb-space-telescope#0048

**q37 Why was the Kepler telescope finally retired?**  
Expected: Ran out of fuel (2018)  
Answer: The Kepler telescope was finally retired because it ran out of fuel after nine and a half years of operation [2]. This depletion of its reaction control system fuel led to the official retirement announcement by NASA on October 30, 2018 [2][5].  
Cited: kepler-space-telescope#0000, kepler-space-telescope#0037

**q38 What fuels the Curiosity rover's power source?**  
Expected: 4.8 kg plutonium-238 dioxide  
Answer: The Curiosity rover's power source is fueled by 4.8 kg (11 lb) of plutonium-238 dioxide [2].  
Cited: curiosity-rover#0006

**q39 Which aircraft made the first powered, controlled flight on another planet?**  
Expected: Ingenuity helicopter  
Answer: The Ingenuity helicopter made the first powered, controlled flight on another planet [1].  
Cited: perseverance-rover#0015

**q40 How much oxygen did the MOXIE experiment produce on Mars?**  
Expected: 122 grams  
Answer: The MOXIE experiment produced 122 grams of oxygen from carbon dioxide on Mars [2][3].  
Cited: perseverance-rover#0007, perseverance-rover#0006

**q41 What made contact with the Opportunity rover stop in 2018?**  
Expected: Planet-wide dust storm  
Answer: Contact with the Opportunity rover stopped in 2018 due to a large planetary-scale dust storm that covered its solar panels, preventing them from generating enough power to maintain communications [1]. The last contact was on June 10, 2018, when the rover's solar panels were no longer generating sufficient power [2].  
Cited: opportunity-rover#0001, opportunity-rover#0009

**q42 Near which part of the Moon did Chandrayaan-3 land?**  
Expected: South pole, 69°S  
Answer: Chandrayaan-3 landed near the lunar south pole, at 69°S [1].  
Cited: chandrayaan-3#0000

**q43 When did a Falcon 9 booster first land vertically after a flight?**  
Expected: Flight 20, December 2015  
Answer: The first time a Falcon 9 booster achieved a controlled vertical landing after a flight was on flight 20 in December 2015 [1][2].  
Cited: falcon-9#0036, falcon-9#0000

**q44 How many astronauts flew around the Moon on Artemis II?**  
Expected: Four  
Answer: Four astronauts flew around the Moon on Artemis II [1].  
Cited: artemis-program#0001
