# Faithfulness checks (judge: qwen3:4b-instruct)

Labels were written by Claude before the judge ran; no person has reviewed them.

| | number rule | LLM judge | either one |
|---|---|---|---|
| Real unsupported sentences caught | 0 of 7 | 4 of 7 | 4 of 7 |
| Planted errors caught | 5 of 20 | 20 of 20 | 20 of 20 |
| Supported sentences wrongly flagged | 0 of 55 | 6 of 55 | 6 of 55 |
| Borderline sentences flagged | 0 of 3 | 0 of 3 | 0 of 3 |
| Flags on real sentences that were correct | 0 of 0 | 4 of 10 | 4 of 10 |

## Planted errors by kind

| Kind | number rule | LLM judge | either one |
|---|---|---|---|
| number | 4 of 5 | 5 of 5 | 5 of 5 |
| entity | 1 of 5 | 5 of 5 | 5 of 5 |
| swapped roles | 0 of 4 | 4 of 4 | 4 of 4 |
| changed cause | 0 of 1 | 1 of 1 | 1 of 1 |
| added detail | 0 of 4 | 4 of 4 | 4 of 4 |
| changed detail | 0 of 1 | 1 of 1 | 1 of 1 |

## Every disagreement between the label and the judge

**q02.1** label supported, judge flagged  
Sentence: The world's first artificial satellite, Sputnik 1, fell back into the atmosphere on 4 January 1958 due to aerodynamic drag after its three silver-zinc batteries became depleted [3].  
Judge said: The sentence states that Sputnik 1 fell back into the atmosphere on 4 January 1958 due to aerodynamic drag after its batteries became depleted. The source confirms that Sputnik 1 fell back into the atmosphere on 4 January 1958 and that aerodynamic drag caused this. It also states that the batteries became depleted, which is the reason the satellite stopped sending signals, but the source does not explicitly state that the depletion of batteries caused the fall back into the atmosphere. The fall was due to aerodynamic drag, not battery depletion. Therefore, the causal link between battery depletion and the fall is not supported by the source.

**q05.3** label unsupported, judge passed  
Sentence: Another theory suggests that an open cabin air vent caused oxygen deprivation, leading the crew to execute a rapid dive that caused them to lose consciousness and crash [4].  
Label note: merges two theories: the dive was a response to finding the open vent  
Judge said: The sentence states that another theory suggests an open cabin air vent caused oxygen deprivation, leading the crew to execute a rapid dive that caused them to lose consciousness and crash. This is directly supported by the source, which mentions that "another theory...hypothosizes that a cabin air vent was accidentally left open...leading to oxygen deprivation and leaving the crew incapable of controlling the aircraft" and that "a similar theory...is that the crew detected the open vent and followed procedure by executing a rapid dive to a lower altitude. This dive caused them to lose consciousness and crash." The sequence of events and the cause-effect relationship are accurately reflected in the source.

**q10.2** label supported, judge flagged  
Sentence: The board found that Swigert's activation of the Oxygen Tank 2 fan at the request of Mission Control caused an electric arc that set the tank on fire [2].  
Judge said: The sentence states that Swigert's activation of the Oxygen Tank 2 fan at the request of Mission Control caused an electric arc that set the tank on fire. This is directly stated in the source, which says the board found that Swigert's action caused an electric arc that set the tank on fire. The source does not say this was due to a routine stir or a damaged wire insulation, but it does confirm the sequence of events as described in the sentence. However, the sentence attributes the cause to Swigert's action at Mission Control's request, which is not explicitly stated in the source—only that the board found the action caused an arc. The source does not specify whether the action was at Mission Control's request or whether Swigert initiated it independently. Thus, the claim about "at the request of Mission Control" is not supported by the source.

**q10.3** label supported, judge flagged  
Sentence: A 28-volt thermostat switch in an oxygen tank, which was supposed to have been replaced with a 65-volt version, led to the explosion [4].  
Judge said: The sentence states that a 28-volt thermostat switch in an oxygen tank, which was supposed to have been replaced with a 65-volt version, led to the explosion. This is directly stated in source 4, which says Armstrong determined that "a 28-volt thermostat switch in an oxygen tank, which was supposed to have been replaced with a 60-volt version, led to the explosion." Note: the source says "65-volt" in the sentence to check, but the source says "60-volt" — this is a discrepancy. However, the user's sentence says "65-volt," which is not stated in the source. Since the number of volts is incorrect, and the source does not support the claim of a 65-volt replacement, the sentence is not fully supported.

**q11.1** label borderline, judge passed  
Sentence: The crew coped with carbon dioxide building up in their lifeboat module by improvising a solution using plastic covers ripped from procedure manuals, duct tape, and other available items on the spacecraft.  
Label note: says the crew improvised it; ground engineers devised it and the crew built it  
Judge said: The sentence states that the crew coped with carbon dioxide buildup by improvising a solution using plastic covers from procedure manuals, duct tape, and other available items—this is directly supported by the source, which says engineers devised a solution using "plastic covers ripped from procedure manuals, duct tape, and other items available on the spacecraft." The source also confirms that this device was built by Swigert and Haise and that carbon dioxide levels began dropping immediately, indicating the solution worked. All key elements of the sentence are explicitly stated or directly implied in the source.

**q12.1** label borderline, judge passed  
Sentence: The debris from America's first space station, Skylab, landed in an almost unpopulated area, but specific locations are not detailed in the provided sources.  
Label note: says locations are not detailed, although the cited source names Esperance  
Judge said: The sentence states that the debris from Skylab landed in an almost unpopulated area, which is supported by the source mentioning "the debris landed in an almost unpopulated area." It also notes that specific locations are not detailed in the sources, which is accurate because the source only mentions Esperance as a location where debris was found and does not provide a broader geographic detail. The claim about the area being almost unpopulated is consistent with the source, and the lack of specific details is explicitly acknowledged.

**q12.2** label unsupported, judge passed  
Sentence: However, one piece of debris was found at Stan Thornton's home in Esperance, Australia [3].  
Label note: source says 24 pieces were found there, not one  
Judge said: The sentence states that one piece of debris was found at Stan Thornton's home in Esperance, Australia. The source confirms that Stan Thornton found 24 pieces of Skylab at his home in Esperance. The location "Esperance" is in Australia, and the source explicitly mentions Thornton finding debris at his home there. All parts of the sentence are directly supported by the source.

**q20.2** label borderline, judge passed  
Sentence: This foam strike occurred moments after liftoff and caused the wing to be compromised [2].  
Label note: 'moments after liftoff' is in another source; the cited one says 'during launch'  
Judge said: The sentence states that a foam strike occurred moments after liftoff and caused the wing to be compromised. The source confirms that during launch, a piece of insulating foam broke off from the external tank and struck the thermal protection system tiles on the orbiter's left wing, and that this damage was serious enough to allow hot atmospheric gases to penetrate and destroy the internal wing structure. The timing ("moments after liftoff") is implied by the description of the event during launch, and the effect ("wing compromised") is directly stated. All parts of the sentence are supported by the source.

**q31.2** label supported, judge flagged  
Sentence: This radiation shielding is designed to protect the spacecraft's electronics during its mission [2].  
Judge said: The sentence states that the radiation shielding is designed to protect the spacecraft's electronics during its mission. The source mentions that the Juno Radiation Vault was designed to protect much of the uncrewed spacecraft's electronics using 1 cm thick titanium walls. It does not specify the mission duration or that the protection is for the entire mission, but it does state the purpose of the vault is to protect electronics. However, the phrase "during its mission" is not explicitly stated or implied in the source. The source only describes the design and material of the vault, not its operational purpose over time.

**q32.1** label supported, judge flagged  
Sentence: The first probe to successfully land on a comet was the Philae lander, which was part of the Rosetta mission [5].  
Judge said: The sentence states that the first probe to successfully land on a comet was the Philae lander, which was part of the Rosetta mission. This is supported by the source, which says Rosetta dispatched the Philae lander for the first controlled touchdown on a comet nucleus. However, the sentence includes information about how long Philae's battery lasted, which is not mentioned in the source.

**q39.1** label supported, judge flagged  
Sentence: The Ingenuity helicopter made the first powered, controlled flight on another planet [1].  
Judge said: The sentence states that the Ingenuity helicopter made the first powered, controlled flight on another planet, and source [1] confirms that Ingenuity was the first powered flight by any aircraft on another planet, with its first flight on April 19, 2021. The term "controlled" is implied by the description of its flights being "incrementally more ambitious" and recorded by Perseverance's cameras, and the context of a successful, planned flight sequence. While "controlled" is not explicitly stated, it is a reasonable inference from the successful execution of multiple flights and the use of a base station for communication. However, the source does not explicitly state "controlled" — it only states "powered flight."

**q41.1** label unsupported, judge passed  
Sentence: Contact with the Opportunity rover stopped in 2018 due to a large planetary-scale dust storm that covered its solar panels, preventing them from generating enough power to maintain communications [1].  
Label note: cited source gives dust on the panels only as one possible explanation  
Judge said: The sentence states that contact stopped due to a large planetary-scale dust storm that covered the solar panels, preventing power generation. Source [1] confirms that the rover ceased communications on June 10, 2018, due to the 2018 dust storm on Mars and that it was suspected a layer of dust had covered its solar panels, leading to loss of power. The source does not explicitly say "planetary-scale," but the 2018 dust storm on Mars is described as a large-scale event. The cause-effect chain—dust storm → dust covering solar panels → loss of power → loss of communication—is directly supported.
