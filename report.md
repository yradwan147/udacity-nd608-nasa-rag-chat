# NASA Mission Intelligence — Sample Queries & Quality Scores

Live RAGAS evaluation against the populated ChromaDB collection
(`nasa_space_missions_text`, 4793 chunks). Model: `gpt-3.5-turbo`,
top-k = `4`, wallclock = `246.73s`.

## Aggregate metrics

| Metric | Mean | Min | Max | n |
|--------|-----:|----:|----:|--:|
| response_relevancy | 0.634 | 0.000 | 0.938 | 8 |
| faithfulness | 0.748 | 0.583 | 1.000 | 8 |
| bleu_score | 0.243 | 0.000 | 0.679 | 8 |
| rouge_score | 0.143 | 0.057 | 0.241 | 8 |
| context_precision | 1.000 | 1.000 | 1.000 | 8 |

## Per-question results

### Q1 (overview, mission=apollo_11)

**Question:** Give a concise overview of the Apollo 11 mission objectives and primary milestones.

**Retrieved sources:**
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | 19900066485_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text

**Answer:**

> **Mission Objectives:**
> - Primary Objective: Perform a manned lunar landing and return safely to Earth.
> - Secondary Objectives: Included 11 objectives from various categories.
> 
> **Primary Milestones:**
> 1. Launch: July 16, 1969, from Kennedy Space Center, Florida.
> 2. Lunar Landing: July 20, 1969, with crew members Neil Armstrong, Michael Collins, and Edwin Aldrin.
> 3. Return: Command module landed in the Pacific Ocean at 195-1/4 hours g.e.t.
> 4. Recovery: Crew donned biological isolation garments, retrieved by helicopter, and taken to U.S.S. Hornet.
> 5. Quarantine: Crew and lunar material samples transported to Lunar Receiving Laboratory in Houston, Texas.

**RAGAS scores:** relevancy=0.642, faithfulness=0.750, bleu=0.206, rouge=0.144, context_precision=1.000

---

### Q2 (emergency, mission=apollo_13)

**Question:** What was the critical emergency that occurred during Apollo 13, and how did the crew and Mission Control respond?

**Retrieved sources:**
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text

**Answer:**

> **Critical Emergency:**
> 
> - **Leak in Cryogenic Oxygen:** There was a serious problem with a leak in the cryogenic oxygen in the Service Module, affecting the electrical power system and breathing oxygen for the crew (Apollo 13 PAO transcript).
> 
> **Response:**
> 
> - **Crew Actions:**
>   - **Moved to Lunar Module (LM):** Two of the Apollo 13 crew members moved into the Lunar Module (LM) (Apollo 13 PAO transcript).
>   - **System Adjustments:** In response to Mission Control instructions, the crew closed the SUIT fan circuit breaker, turned off the GLYCOL pump, verified fuel cell pumps were off, turned off O2 fans in tank 2, and made adjustments to the fuel cell pumps (Apollo 13 PAO transcript).
> 
> - **Mission Control Actions:**
>   - **Instructions to Crew:** Mission Control provided specific instructions to the crew regarding system adjustments and actions to take in response to the emergency (Apollo 13 PAO transcript).
>   - **Monitoring and Support:** Mission Control closely monitored the situation, provided guidance to the crew, and worked on solutions to address the emergency (Apollo 13 PAO transcript).
> 
> **Note:** For further details on the ongoing response and resolution of the emergency, additional transcripts or documents may provide more information.

**RAGAS scores:** relevancy=0.522, faithfulness=0.750, bleu=0.152, rouge=0.121, context_precision=1.000

---

### Q3 (disaster_analysis, mission=challenger)

**Question:** Analyze what caused the Challenger (STS-51-L) disaster and which decisions contributed to it.

**Retrieved sources:**
- challenger | 108-AAG_STS-51L_Mission_Audio_transcript
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript

**Answer:**

> **Challenger Disaster Analysis:**
> 
> **Cause of Disaster:**
> - The Challenger disaster occurred approximately 1 minute and a half after launch from the Kennedy Space Center.
> - The explosion of the Space Shuttle Challenger led to a national tragedy.
> - Preliminary searches of the ocean where Challenger impacted did not reveal any evidence that the crew survived ([1] Challenger | Source: 108-AAG_STS-51L_Mission_Audio_transcript).
> 
> **Contributing Decisions:**
> - The decision to launch Challenger was made based on the belief that the shuttle was quite ready to go, and there was no pressure to launch despite previous delays ([3] Challenger | Source: 109-AAG_STS-51L_Mission_Audio_transcript).
> - Flight safety was stated as the number one priority in the space shuttle program, and a detailed assessment of the circumstances leading to the disaster was planned to understand what occurred ([2] Challenger | Source: 109-AAG_STS-51L_Mission_Audio_transcript).
> 
> **Additional Information Needed:**
> - The specific technical reasons for the explosion and any engineering or mechanical failures that contributed to the disaster are not provided in the available transcripts.
> - Further investigation reports or technical analyses would be required to provide a more detailed understanding of the causes and contributing factors to the Challenger disaster.

**RAGAS scores:** relevancy=0.000, faithfulness=0.714, bleu=0.229, rouge=0.134, context_precision=1.000

---

### Q4 (crew, mission=apollo_11)

**Question:** Who were the crew members of Apollo 11 and what were their individual roles during the mission?

**Retrieved sources:**
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | 19900066485_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | a11transscript_cm_textract_full_text

**Answer:**

> **Crew Members and Roles in Apollo 11:**
> 
> 1. **Neil A. Armstrong (Commander):**
>    - Role: Commander of the mission.
> 
> 2. **Michael Collins (Command Module Pilot):**
>    - Role: Command Module Pilot.
> 
> 3. **Edwin E. Aldrin, Jr. (Lunar Module Pilot):**
>    - Role: Lunar Module Pilot.
> 
> (Source: Apollo 11 NASA_NTRS_Archive_19710015566_textract_full_text)

**RAGAS scores:** relevancy=0.938, faithfulness=1.000, bleu=0.081, rouge=0.057, context_precision=1.000

---

### Q5 (technical, mission=apollo_13)

**Question:** What technical systems on the Apollo 13 Lunar Module were used to keep the crew alive after the oxygen tank failure?

**Retrieved sources:**
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text
- apollo_13 | AS13_PAO_textract_full_text

**Answer:**

> **Life Support Systems on Apollo 13 Lunar Module:**
> 
> - **Batteries:** The crew was instructed to get the batteries in high taps (Activation 12, Step 3 - AS13_PAO_textract_full_text).
>   
> - **Consumables:** The Lunar Module served as a lifeboat with consumables like oxygen and electrical power to bring the crew back to Earth (AS13_PAO_textract_full_text).
>   
> - **Descent Propulsion System:** The Lunar Module's descent propulsion system was used to propel the entire spacecraft stack to higher velocity for the return to Earth (AS13_PAO_textract_full_text).
> 
> These systems were crucial in sustaining the crew's life after the oxygen tank failure on Apollo 13.

**RAGAS scores:** relevancy=0.865, faithfulness=0.750, bleu=0.186, rouge=0.096, context_precision=1.000

---

### Q6 (timeline, mission=apollo_11)

**Question:** Build a step-by-step timeline of key events during Apollo 11 from launch through lunar landing.

**Retrieved sources:**
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | 19900066485_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text

**Answer:**

> **Launch and Earth Orbit:**
> - The Apollo 11 space vehicle was launched on July 16, 1969, at 8:32 a.m. e.s.t. from Kennedy Space Center, Florida (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - The spacecraft and the S-IVB were inserted into a 100.7- by 99.2-mile earth parking orbit (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - After a 2-1/2-hour checkout period, the spacecraft/S-IVB combination was injected into the translunar phase of the mission (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> 
> **Translunar Phase:**
> - Activities during earth orbit checkout, Translunar Injection (TLI), transposition and docking, spacecraft ejection, and translunar coast were similar to those of Apollo 10 (Source: NASA_NTRS_Archive_19900066485_textract_full_text).
> - Only one midcourse correction was performed during this phase (Source: NASA_NTRS_Archive_19900066485_textract_full_text).
> 
> **Lunar Landing:**
> - The lunar module landed on the Moon on July 20, 1969 (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - Neil Armstrong and Edwin Aldrin became the first humans to walk on the Moon (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - Lunar material samples were collected, and surface photographs were taken (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> 
> **Return to Earth:**
> - The lunar module lifted off from the Moon on July 21, 1969 (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - The command module landed in the Pacific Ocean at 195-1/4 hours g.e.t. (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - The crew donned biological isolation garments and were retrieved by helicopter to the primary recovery ship, U.S.S. Hornet (Source: NASA_NTRS_Archive_19710015566_textract_full_text).
> - The crew and lunar material samples were placed in the Mobile Quarantine Facility for transport to the Lunar Receiving Laboratory in Houston, Texas (Source: NASA_NTRS_Archive_19710015566_textract_full_text).

**RAGAS scores:** relevancy=0.490, faithfulness=0.583, bleu=0.679, rouge=0.241, context_precision=1.000

---

### Q7 (communication, mission=all)

**Question:** What communication procedures did Mission Control use with the spacecraft during these Apollo and Shuttle missions?

**Retrieved sources:**
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text
- apollo_11 | NASA_NTRS_Archive_19710015566_textract_full_text

**Answer:**

> **Apollo 11 Communication Procedures:**
> 
> - S-band communications system provided good-quality voice communication.
> - Command module and lunar module up-data links had nominal performance.
> - Real-time and playback telemetry performance was excellent.
> - Color television pictures of high quality were received from the command module.
> - Two-way phase lock was regained when the crew acquired the high-gain antenna in the narrow beamwidth.
> - Extravehicular activity was relayed through the Manned Space Flight Network.
> - Primary coverage of extravehicular activity was provided by 210-foot antennas at Goldstone, California, and Parkes, Australia.
> - Backup coverage was provided by 85-foot antennas at Goldstone, California, and Honeysuckle Creek, Australia.
> - Voice communications during extravehicular activity were satisfactory, with some breakup primarily associated with the Lunar Module Pilot.
> - Parkes receiving station was used as the primary receiving station for real-time television transmissions.
> 
> **Challenger (STS-51-L) Communication Procedures:**
> 
> - The Challenger mission document does not provide specific details on communication procedures used by Mission Control with the spacecraft.
> 
> If you need more detailed information on the communication procedures for the Challenger mission, further documents or sources would need to be consulted.

**RAGAS scores:** relevancy=0.737, faithfulness=0.833, bleu=0.414, rouge=0.237, context_precision=1.000

---

### Q8 (lessons_learned, mission=challenger)

**Question:** What major lessons did NASA take away from the Challenger investigation that affected future shuttle operations?

**Retrieved sources:**
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript
- challenger | 109-AAG_STS-51L_Mission_Audio_transcript
- challenger | 108-AAG_STS-51L_Mission_Audio_transcript

**Answer:**

> **Lessons from the Challenger Investigation:**
> 
> 1. **Importance of Safety and Decision-Making** (Challenger | Source: 109-AAG_STS-51L_Mission_Audio_transcript):
>    - The Challenger investigation underscored the risks inherent in manned flight and highlighted doubts about the shuttle's ability to meet national launch needs.
>    - The decision to launch involves a complex process that includes input from various levels within NASA, from administrative to project engineers. This process was reevaluated to prioritize safety and thorough decision-making.
> 
> 2. **Contingency Planning** (Challenger | Source: 109-AAG_STS-51L_Mission_Audio_transcript):
>    - NASA emphasized the need for contingency plans for a wide range of situations, including major accidents and minor problems or delays. This planning was crucial to ensure the shuttle program's resilience and ability to meet commitments.
> 
> 3. **Team Collaboration in Investigations** (Challenger | Source: 109-AAG_STS-51L_Mission_Audio_transcript):
>    - Following the Challenger accident, various NASA centers, including the Marshall Space Flight Center, played a significant role in investigating the cause of the tragedy. This collaborative effort highlighted the importance of a team approach in addressing and learning from failures.
> 
> These lessons from the Challenger investigation influenced NASA's approach to future shuttle operations, emphasizing safety, thorough decision-making processes, robust contingency planning, and collaborative investigation efforts to enhance mission success and crew safety.

**RAGAS scores:** relevancy=0.877, faithfulness=0.600, bleu=0.000, rouge=0.113, context_precision=1.000

---
