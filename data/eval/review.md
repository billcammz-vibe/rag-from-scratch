# Eval set review

Check each question: is it clear? Is the answer right? Does every quote answer it?
Is a valid answer missing? To change something, edit `questions.jsonl` (this page is
generated from it), then run `python -m rag.cli review` and `python -m rag.cli evaluate`.

## q01 (direct) How big across was the first artificial satellite, Sputnik 1?

Expected answer: **58 cm (585 mm)**  
Correct chunks (2): sputnik-1#0000, sputnik-1#0013

- Sputnik 1: “polished metal sphere 58 cm (23 in) in diameter”
- Sputnik 1: “585-millimetre (23.0 in) diameter sphere”

## q02 (paraphrase) What finally happened to the world's first artificial satellite?

Expected answer: **Burned up on reentry on 4 January 1958**  
Correct chunks (2): sputnik-1#0000, sputnik-1#0001

- Sputnik 1: “Sputnik 1 burned up while reentering Earth's atmosphere”
- Sputnik 1: “caused it to fall back into the atmosphere on 4 January 1958”

## q03 (direct) How long did the Vostok 1 flight last from launch to landing?

Expected answer: **108 minutes**  
Correct chunks (5): vostok-1#0000, vostok-1#0029, yuri-gagarin#0000, yuri-gagarin#0015, yuri-gagarin#0016

- Vostok 1: “The flight took 108 minutes from launch to landing.”
- Vostok 1: “duration in orbital flight—108 minutes”
- Yuri Gagarin: “The flight took 108 minutes.”
- Yuri Gagarin: “which orbited for 108 minutes before returning to Earth”

## q04 (paraphrase) Did the first man in space stay inside his capsule all the way to the ground?

Expected answer: **No, he ejected and parachuted separately**  
Correct chunks (4): vostok-1#0000, vostok-1#0021, vostok-1#0029, yuri-gagarin#0016

- Vostok 1: “Gagarin parachuted to the ground separately from his capsule”
- Vostok 1: “two seconds later Gagarin was ejected”
- Yuri Gagarin: “Gagarin ejected from the descending capsule as planned and landed using a parachute”
- Vostok 1: “contemporary Soviet sources stated that Gagarin had parachuted separately to the ground”

## q05 (direct) How did Yuri Gagarin die?

Expected answer: **MiG-15 crash during a flight with Vladimir Seryogin**  
Correct chunks (5): yuri-gagarin#0001, yuri-gagarin#0026, yuri-gagarin#0027, yuri-gagarin#0028, yuri-gagarin#0029

- Yuri Gagarin: “Gagarin died five weeks later, when the MiG-15 that he was piloting”
- Yuri Gagarin: “Gagarin and flight instructor Vladimir Seryogin died when their MiG-15UTI crashed”
- Yuri Gagarin: “could not react properly to bring the MiG-15 out of its spin”
- Yuri Gagarin: “second was Gagarin's plane crashing”
- Yuri Gagarin: “The resulting turbulence would have sent the MiG-15UTI into an uncontrolled spin.”
- Yuri Gagarin: “the commission's original conclusion was that Gagarin or Seryogin had manoeuvred sharply”

## q06 (direct) What were the first words Neil Armstrong said on stepping onto the Moon?

Expected answer: **One small step...**  
Correct chunks (6): apollo-11#0002, apollo-11#0047, apollo-program#0052, neil-armstrong#0001, neil-armstrong#0002, neil-armstrong#0042

- Neil Armstrong: “he famously said: "That's one small step”
- Neil Armstrong: “then said, "That's one small step”
- Apollo 11: “Stepping onto the lunar surface, Armstrong declared”
- Apollo 11: “Armstrong stepped off Eagle's landing pad and declared”
- Apollo program: “That's one small step for [a] man, one giant leap for mankind.”

## q07 (detail) How much did the Apollo program cost?

Expected answer: **$25.4 billion**  
Correct chunks (2): apollo-program#0010, apollo-program#0063

- Apollo program: “Apollo cost $25.4 billion”
- Apollo program: “the largest commitment of resources ($25 billion”

## q08 (detail) How much lunar material did the Apollo 11 astronauts bring up to the lunar module in their sample boxes?

Expected answer: **21.55 kg**  
Correct chunks (2): apollo-11#0001, apollo-11#0056

- Apollo 11: “two sample boxes containing 21.55 kilograms (47.5 lb)”
- Apollo 11: “collecting 21.5 kg (47.5 lb) of lunar material”

## q09 (paraphrase) Which Apollo 11 crew member stayed in orbit while the other two walked on the Moon?

Expected answer: **Michael Collins**  
Correct chunks (9): apollo-11#0000, apollo-11#0001, apollo-11#0036, apollo-11#0057, apollo-11#0059, apollo-11#0060, apollo-13#0003, apollo-program#0000, neil-armstrong#0001

- Apollo 11: “while Collins remained in lunar orbit aboard the CM Columbia”
- Apollo 11: “Collins, alone aboard Columbia, inspected Eagle”
- Apollo 11: “as he remained onboard Columbia in orbit around the Moon”
- Apollo 11: “lifted off in Eagle's ascent stage to rejoin Collins aboard Columbia in lunar orbit”
- Apollo 13: “while Michael Collins orbited the Moon in Command Module Columbia”
- Apollo program: “while Michael Collins remained in lunar orbit”
- Neil Armstrong: “while Michael Collins remained in lunar orbit”

## q10 (direct) What caused the explosion on Apollo 13?

Expected answer: **Stirring oxygen tank ignited damaged wire insulation**  
Correct chunks (3): apollo-13#0000, apollo-13#0044, apollo-program#0055

- Apollo 13: “A routine stir of an oxygen tank ignited damaged wire insulation inside it”
- Apollo 13: “Damaged Teflon insulation on the wires to the stirring fan inside Oxygen Tank 2 allowed the wires to short circuit”
- Apollo program: “a combination of damage of the tank in the factory”

## q11 (paraphrase) How did the Apollo 13 crew cope with carbon dioxide building up in their lifeboat module?

Expected answer: **Improvised adapter ('the mailbox') for CM canisters**  
Correct chunks (2): apollo-13#0001, apollo-13#0033

- Apollo 13: “Engineers on the ground devised a way to bridge the gap”
- Apollo 13: “the crew and mission controllers were successful in improvising a solution”

## q12 (paraphrase) Where did the debris from America's first space station end up when it fell?

Expected answer: **Indian Ocean and Western Australia**  
Correct chunks (3): skylab#0001, skylab#0009, skylab#0056

- Skylab: “scattering debris across the Indian Ocean and Western Australia”
- Skylab: “Debris showered Western Australia”
- Skylab: “Debris landed about 300 miles (480 km) east of Perth, Western Australia”

## q13 (direct) Which cargo spacecraft crashed into Mir and depressurised the Spektr module?

Expected answer: **Progress M-34**  
Correct chunks (2): mir#0054, mir#0071

- Mir: “Progress M-34 collided with solar arrays on the Spektr module”
- Mir: “Progress M-34 striking Spektr and puncturing the module”

## q14 (detail) Who holds the record for the longest single spaceflight, and how long was it?

Expected answer: **Valeri Polyakov, 437 days**  
Correct chunks (3): mir#0000, mir#0038, mir#0051

- Mir: “Valeri Polyakov, who spent 437 days on the station”
- Mir: “the 437-day flight of Valeri Polyakov”
- Mir: “Polyakov completing his record-breaking 437-day spaceflight”

## q15 (direct) When did people first begin living on the International Space Station?

Expected answer: **2 November 2000, Expedition 1**  
Correct chunks (2): international-space-station#0001, international-space-station#0023

- International Space Station: “Long-term occupancy began with the arrival of the Expedition 1 crew on 2 November 2000”
- International Space Station: “The first crew, Expedition 1, arrived that November”

## q16 (paraphrase) Where do short-term visitors to the ISS sleep?

Expected answer: **Tethered sleeping bags on walls or in their spacecraft**  
Correct chunks (1): international-space-station#0110

- International Space Station: “Visiting crew members use tethered sleeping bags attached to available wall space”

## q17 (detail) How many missions did the Space Shuttle fly in total?

Expected answer: **135**  
Correct chunks (5): space-shuttle-program#0000, space-shuttle-program#0005, space-shuttle-program#0010, space-shuttle-program#0011, space-shuttle-program#0026

- Space Shuttle program: “It flew 135 missions and carried 355 astronauts”
- Space Shuttle program: “In the course of 135 missions flown”
- Space Shuttle program: “With 135 missions, and the total cost”
- Space Shuttle program: “83 of the 135 Space Shuttle missions”

## q18 (direct) Why did the Space Shuttle Challenger break apart?

Expected answer: **O-ring seal failure in a right SRB joint**  
Correct chunks (4): space-shuttle-challenger-disaster#0000, space-shuttle-challenger-disaster#0001, space-shuttle-challenger-disaster#0042, space-shuttle-program#0012

- Space Shuttle Challenger disaster: “The cause of the disaster was the failure of the primary and secondary O-ring seals”
- Space Shuttle program: “the problems began due to an O-ring failure on the right solid rocket booster”
- Space Shuttle Challenger disaster: “the cause of the accident was hot gas blowing past the O-rings”
- Space Shuttle Challenger disaster: “Shortly after liftoff the seals were breached, and hot pressurized gas from within the SRB leaked through the joint”

## q19 (paraphrase) How did a famous physicist show on television why cold weather mattered in the Challenger accident?

Expected answer: **Feynman put rubber in cold water**  
Correct chunks (1): space-shuttle-challenger-disaster#0044

- Space Shuttle Challenger disaster: “Feynman demonstrated the loss of rubber's elasticity in cold temperatures using a glass of cold water”

## q20 (direct) What damaged Columbia's wing during its final launch?

Expected answer: **Insulating foam from the external tank**  
Correct chunks (4): space-shuttle-challenger-disaster#0052, space-shuttle-columbia-disaster#0000, space-shuttle-columbia-disaster#0011, space-shuttle-program#0014

- Space Shuttle Columbia disaster: “a piece of the insulating foam broke off from the Space Shuttle external tank and struck”
- Space Shuttle Columbia disaster: “the foam struck the reinforced carbon–carbon (RCC) panels on Columbia's left wing”
- Space Shuttle program: “a piece of foam separating from the external tank moments after liftoff”
- Space Shuttle Challenger disaster: “The cause was bipod foam from the external tank striking”

## q21 (paraphrase) What message did the Voyager probes carry for any aliens who might find them?

Expected answer: **Golden Record with pictures and sounds of Earth**  
Correct chunks (3): voyager-1#0039, voyager-2#0027, voyager-program#0026

- Voyager program: “Both spacecraft carry a 12-inch (30 cm) golden phonograph record”
- Voyager 1: “Both Voyager space probes carry a gold-plated audio-visual disc, a compilation”
- Voyager 2: “Both Voyager space probes carry a gold-plated audio-visual disc in the event”

## q22 (confusable) Which Voyager spacecraft took the Pale Blue Dot photograph, and when?

Expected answer: **Voyager 1, 14 February 1990**  
Correct chunks (2): voyager-1#0017, voyager-program#0027

- Voyager 1: “On February 14, 1990, Voyager 1 took the first "family portrait" of the Solar System”
- Voyager program: “Pale Blue Dot is a photograph of Earth taken on February 14, 1990, by the Voyager 1 space probe”

## q23 (confusable) When did Voyager 2 make its closest approach to Neptune?

Expected answer: **August 25, 1989**  
Correct chunks (1): voyager-2#0018

- Voyager 2: “closest approach to Neptune occurred on August 25, 1989”

## q24 (detail) When was the last signal from Pioneer 10 received?

Expected answer: **January 23, 2003**  
Correct chunks (2): pioneer-10#0001, pioneer-10#0019

- Pioneer 10: “The last signal from Pioneer 10 was received on January 23, 2003”
- Pioneer 10: “The final signal from the spacecraft was received on January 23, 2003”

## q25 (paraphrase) What equipment failure limited how fast the Galileo Jupiter probe could send data home?

Expected answer: **High-gain antenna failed to deploy**  
Correct chunks (2): galileo-spacecraft#0013, juno-spacecraft#0034

- Galileo (spacecraft): “a large high-gain antenna which failed to deploy during the mission”
- Juno (spacecraft): “slow data rate of 1000 bit/s (at maximum compression level) due to the failure of its high gain antenna”

## q26 (confusable) Why was the Galileo spacecraft deliberately destroyed?

Expected answer: **To avoid contaminating Jupiter's moons (Europa)**  
Correct chunks (2): galileo-spacecraft#0001, galileo-spacecraft#0031

- Galileo (spacecraft): “Galileo was intentionally destroyed in Jupiter's atmosphere on September 21, 2003, to prevent it from contaminating”
- Galileo (spacecraft): “the main spacecraft was deliberately crashed into Jupiter on September 21, 2003, to prevent forward contamination”

## q27 (confusable) On what date did the Huygens lander touch down on Titan?

Expected answer: **14 January 2005**  
Correct chunks (2): cassini-huygens#0002, cassini-huygens#0043

- Cassini–Huygens: “Huygens landed by parachute on Titan on January 14, 2005”
- Cassini–Huygens: “It entered the atmosphere of Titan on January 14, 2005”

## q28 (confusable) How did the Cassini mission end?

Expected answer: **Deliberately entered Saturn's atmosphere, 15 Sep 2017**  
Correct chunks (7): cassini-huygens#0001, cassini-huygens#0002, cassini-huygens#0003, cassini-huygens#0008, cassini-huygens#0062, cassini-huygens#0063, cassini-huygens#0065

- Cassini–Huygens: “Cassini's trajectory took it into Saturn's upper atmosphere and it burned up”
- Cassini–Huygens: “Cassini was de-orbited to burn up in Saturn's upper atmosphere”
- Cassini–Huygens: “sent the probe into Saturn's atmosphere to be destroyed”
- Cassini–Huygens: “then an entry into Saturn's atmosphere on September 15, 2017, to destroy the spacecraft”
- Cassini–Huygens: “the mission was ended with a dive into Saturn's atmosphere on September 15”
- Cassini–Huygens: “Grand Finale (spacecraft directed into Saturn)”
- Cassini–Huygens: “Cassini's atmospheric entry on Saturn ended the mission”

## q29 (paraphrase) Whose remains are travelling aboard the New Horizons probe?

Expected answer: **Clyde Tombaugh's ashes**  
Correct chunks (1): new-horizons#0009

- New Horizons: “About 30 grams (1 oz) of Clyde Tombaugh's ashes are aboard the spacecraft”

## q30 (detail) Unlike earlier outer-planet missions, how is the Juno spacecraft powered?

Expected answer: **Solar panels**  
Correct chunks (2): juno-spacecraft#0001, juno-spacecraft#0031

- Juno (spacecraft): “Juno is powered by solar panels”
- Juno (spacecraft): “Juno is the first mission to Jupiter and the Outer Solar System to use solar panels”

## q31 (detail) How are Juno's electronics protected from Jupiter's radiation?

Expected answer: **Titanium radiation vault**  
Correct chunks (2): juno-spacecraft#0011, skylab#0030

- Juno (spacecraft): “The Juno Radiation Vault, with 1-centimeter-thick titanium walls”
- Skylab: “A later example of a radiation vault is the Juno Radiation Vault”

## q32 (paraphrase) What was the first probe to successfully land on a comet, and how long did its battery last?

Expected answer: **Philae; two days**  
Correct chunks (1): rosetta-spacecraft#0000

- Rosetta (spacecraft): “Philae performed the first successful landing on a comet, though its battery power ran out two days later”

## q33 (detail) How fast was the Parker Solar Probe moving at its closest approach to the Sun in 2024?

Expected answer: **690,000 km/h (191 km/s)**  
Correct chunks (3): new-horizons#0080, parker-solar-probe#0000, parker-solar-probe#0008

- Parker Solar Probe: “its speed relative to the Sun was 690,000 km/h”
- New Horizons: “191 km/s (690,000 km/h; 430,000 mph)”
- Parker Solar Probe: “it achieved a velocity of 690,000 km/h”

## q34 (paraphrase) What was wrong with the Hubble Space Telescope's mirror after launch?

Expected answer: **Ground to wrong shape; spherical aberration**  
Correct chunks (5): hubble-space-telescope#0001, hubble-space-telescope#0030, hubble-space-telescope#0032, hubble-space-telescope#0034, james-webb-space-telescope#0023

- Hubble Space Telescope: “its main mirror had been ground incorrectly, resulting in spherical aberration”
- Hubble Space Telescope: “the primary mirror had been polished to the wrong shape”
- Hubble Space Telescope: “introducing severe spherical aberration, a flaw in which”
- Hubble Space Telescope: “resulted in the mirror being ground very precisely but to the wrong shape”
- Hubble Space Telescope: “the mirror had been ground so precisely to the wrong shape”
- James Webb Space Telescope: “to compensate for the spherical aberration in its primary mir”

## q35 (detail) How large is the primary mirror of the James Webb Space Telescope?

Expected answer: **6.5 m**  
Correct chunks (3): james-webb-space-telescope#0001, james-webb-space-telescope#0003, james-webb-space-telescope#0010

- James Webb Space Telescope: “Webb's primary mirror is a 6.5 m (21 ft)-diameter”
- James Webb Space Telescope: “Webb has a 6.5-meter-diameter (21-foot)”
- James Webb Space Telescope: “together create a 6.5-meter-diameter (21 ft) mirror”

## q36 (direct) Which rocket launched the James Webb Space Telescope?

Expected answer: **Ariane 5**  
Correct chunks (3): hubble-space-telescope#0094, james-webb-space-telescope#0000, james-webb-space-telescope#0048

- James Webb Space Telescope: “was launched on 25 December 2021 on an Ariane 5 rocket”
- Hubble Space Telescope: “was launched on December 25, 2021, on an Ariane 5 rocket”
- James Webb Space Telescope: “25 December 2021 on an Ariane 5 rocket that lifted off from the Guiana Space Centre”

## q37 (paraphrase) Why was the Kepler telescope finally retired?

Expected answer: **Ran out of fuel (2018)**  
Correct chunks (3): kepler-space-telescope#0004, kepler-space-telescope#0037, kepler-space-telescope#0069

- Kepler space telescope: “after the spacecraft ran out of fuel, NASA announced that the telescope would be retired”
- Kepler space telescope: “which ended in 2018 when it ran out of fuel”
- Kepler space telescope: “the Kepler space telescope, having run out of fuel”

## q38 (detail) What fuels the Curiosity rover's power source?

Expected answer: **4.8 kg plutonium-238 dioxide**  
Correct chunks (2): curiosity-rover#0006, curiosity-rover#0007

- Curiosity (rover): “Curiosity's RTG is fueled by 4.8 kg (11 lb) of plutonium-238 dioxide”
- Curiosity (rover): “The MMRTG produces less power over time as its plutonium fuel decays”

## q39 (paraphrase) Which aircraft made the first powered, controlled flight on another planet?

Expected answer: **Ingenuity helicopter**  
Correct chunks (2): perseverance-rover#0000, perseverance-rover#0015

- Perseverance (rover): “Ingenuity, which in April 2021 performed the first powered and controlled flight on another planet”
- Perseverance (rover): “It was the first powered flight by any aircraft on another planet.”

## q40 (direct) How much oxygen did the MOXIE experiment produce on Mars?

Expected answer: **122 grams**  
Correct chunks (2): perseverance-rover#0006, perseverance-rover#0007

- Perseverance (rover): “The MOXIE experiment produced 122 grams of oxygen”

## q41 (confusable) What made contact with the Opportunity rover stop in 2018?

Expected answer: **Planet-wide dust storm**  
Correct chunks (2): opportunity-rover#0001, opportunity-rover#0009

- Opportunity (rover): “Due to the planetary 2018 dust storm on Mars, Opportunity ceased communications”
- Opportunity (rover): “a large planetary-scale dust storm developed”

## q42 (direct) Near which part of the Moon did Chandrayaan-3 land?

Expected answer: **South pole, 69°S**  
Correct chunks (4): chandrayaan-3#0000, chandrayaan-3#0003, chandrayaan-3#0040, chandrayaan-3#0043

- Chandrayaan-3: “touched down near the lunar south pole, at 69°S”
- Chandrayaan-3: “the first in human history to achieve a soft landing near the lunar south pole”
- Chandrayaan-3: “began acting as a location marker close to the lunar south pole”
- Chandrayaan-3: “successful landing of Chandrayaan 3 near the moon's south pole”
- Chandrayaan-3: “becoming the first spacecraft to successfully land close to the south pole of the Moon”

## q43 (detail) When did a Falcon 9 booster first land vertically after a flight?

Expected answer: **Flight 20, December 2015**  
Correct chunks (5): falcon-9#0000, falcon-9#0010, falcon-9#0024, falcon-9#0025, falcon-9#0036

- Falcon 9: “a feat which was first achieved on flight 20 in December 2015”
- Falcon 9: “Flight 20, Orbcomm OG-2 — first vertical landing”
- Falcon 9: “Its first successful landing came in December 2015”
- Falcon 9: “The landing was successful and the booster was recovered. This was the first time in history”

## q44 (direct) How many astronauts flew around the Moon on Artemis II?

Expected answer: **Four**  
Correct chunks (3): artemis-program#0000, artemis-program#0001, artemis-program#0004

- Artemis program: “Artemis II sent four astronauts on a lunar flyby in 2026”
- Artemis program: “The four crew members performed extensive testing”
