# Living World Project Brief

**Codex · December 11, 2026.** [Current handoff](PROJECT_HANDOFF.md) · [Project map with original discussions and build evidence](reviews/2026-12-11_codex_project_context.md) · [Culture, fulfilment and local judgement](reports/How%20culture%20shapes%20a%20life.md)

Claude’s November 29, 2026 brief, with selected additions from Codex. This is the shared starting point for the game’s direction, requirements, and future possibilities. Spencer’s newest explicit direction governs. `NEXT_TASK.md` tracks the active work, `STATUS.md` tracks build results, and section 13 points to original records for exact wording and evidence.

## How to read it

Every item carries one label:

- **[Req]** Requirement: Spencer stated it (his words are in CONVERSATION_RECORD.md and PROJECT_UNDERSTANDING.md).
- **[Pos]** Possibility: proposed, or Spencer said "maybe", "later", "if it works". Not committed.
- **[Ass]** Assumption: an AI's reading or a test setting that nobody has confirmed with Spencer.

Terms: **actor** = anyone who acts in the world, player or villager (same rules for both). **Headless** = run with no graphics. **Switch** = a feature that can be turned off so the world behaves exactly as before. **Test setting** = a number chosen to try something, never a design decision. **Fingerprint** = a short code summarising a run's final state; the same code means the same run.

Authority order: Spencer's newest explicit word, then the Nov 28 engine direction (section 2), then older text. Labels from DESIGN_BRIEF.md ([Decided], [Direction], [Proposed], [Open], [Late-stage]) map roughly: Direction/Decided = Req; Proposed/Late-stage = Pos; Claude/Codex readings = Ass.

---

## 1. The dream

- **Spencer’s design direction, December 6, 2026.** Favor systems that serve several parts of a resident’s life. Conversation should carry what people say, learn and intend into their decisions across activities. Ordinary character stats should provide a common foundation for work, movement, reactions and combat. When discussing a feature, ask which existing system could produce the behavior and how another activity could use the same rule.

- **[Req]** A sandbox world where people have their own lives and stories whether or not the player is present. Those stories create problems and openings the player can join, change, or ignore. The player is "one more person" under the same rules as everyone.
- **[Req]** It is an **adventure game, not a god game**. The player is a character (later possibly kids or a new character sharing a skill tree). Fun = freedom to do anything and be part of anything: combat and adventure fed by the living world, or business, a job, relationships, gossip, "play it like GTA", settle as a trader, build a town through its economy, or try to take a kingdom.
- **[Req]** Minimum form if technology bottlenecks us: Emily chills in a town as a farmer and talks to residents, and still joins Spencer on adventures where travelling is itself interesting because cause and effect is visible everywhere. Grandest form: the full sandbox above.
- **[Req]** A simulation of a **world**, not of an economy. The economy exists to drive people toward their goals and needs, from hamlet to town, city, capital, mayor, city government, kingdom.
- **[Req]** **No authored quests, no hand-written stories** until the simulation is proven. Things to do come from what residents need. A "narrative brain" (storyteller layer) may later pick a quest type for far regions.
- **[Req]** Order of building: first a stable "utopia" where everyone's needs can be met and the system works. Then drama from what goes wrong (poverty, bandits, monsters), then special towns. Big shake-ups too early are unwanted; first make ordinary life interesting, like cozy games. Nothing is tuned to look kinder. Some places are "Shire" quiet; some cultures are harsh.
- **[Req]** Success now: sitting in a small slice of town and seeing simulated stories come out of it. "Even just standing in the world and seeing an interesting living world come out would be a huge success." Spencer is the only judge of whether it reads as alive; no metric replaces his read.
- **[Req]** **Priority principle (Spencer, Dec 1):** perceiving and living in the town is the hard, expensive part; adventure is comparatively easy to design and make fun. The effort goes into making the simulation interesting and readable, and later animated.
- **[Req]** Spencer rejected designing scripted scenes (Nov 26). Behaviour should emerge from needs.
- **[Req]** Scale path: ~200-place settlement with connected small settlements, passively interesting (relationships, economy) before expanding; then more towns, a regional economy, a country. The current 3D test platform is Unreal. See section 2.

## 2. Engine direction (Nov 28, agreed by Spencer, Claude, Codex)

1. **[Req]** **Rust is the one testing engine.** The C++ city stays buildable in reserve (Rust inside Unreal is unproven; Spencer may revert). The Fable browser build and the combat yard are frozen references. At each milestone compare one matched scene on old and new; no constant head-to-head.
2. **[Req]** **Milestone 1** = every feature of the old engines ported to Rust, in the same deep way. Judged by "nothing missing" and "feels better". Claude's list and Codex's 16-row list were compared on Nov 28 and agree except extras listed in section 11.
3. **[Req]** Player and NPC share the same acts, possibility rules and execution. Differences only through role, institution, authority, never "because player". Test: if a resident could not do it, or the player could not, it is built wrong.
4. **[Req]** **Conversation first** (section 4).
5. **[Req]** Routines are job-preset by town/culture and known on hiring (not story-generated). Morning meeting: actors gather and a leader says "listen up". Actors carry groups with rank (household, workplace, later institutions), hidden unless asked.
6. **[Req]** Fights grow out of what is said and done. Onlookers react by their own choices. Fists are non-lethal for now (strength may later cause accidental deaths, which is a story). Local custom decides whether onlookers call the reeve or cheer. Breaking up a fight is a risky act. Basic combat for now; a mistimed parry costs something.
7. **[Req]** **Two views**: *resident view* (only that resident's senses and knowledge) and *director view* (free camera, time control, mind-seeing, testing); different controls, one switch button. The player in resident view is not a god and never sees the numbers (a "magic journal" item is a late idea).
8. **[Req]** **Full depth everywhere.** Simplify only after a measurement shows trouble, Spencer chooses what, and never near the played actor or the director camera.
9. **[Req]** **Milestone 2** = institutions (orders passed down chains by choice, up to government/empire) and appointments ("meet here at this time").
10. **[Req]** First fixes (Nov 28): fight target picker (sleeper through a wall, fixed), wolf identity swap, knockdown counted as a loss.
11. **[Req]** The simulation comes first and is built and tested headless. Unreal is a periodic visual check; Unreal milestone 4 is parked, not cancelled.
12. **[Req]** **Controller-first gameplay.** Spencer confirmed on November 29, 2026 that resident gameplay and its Unreal UI are designed and tested on controller first. Keyboard gameplay bindings can follow the controller design. Keyboard controls can support testing and director view. [Recorded direction](CONVERSATION_RECORD.md#controller-first-a-director-that-edits-variables--november-29-2026)

### Build versions

These revisions identify the evidence used here. See [STATUS](STATUS.md) for subsequent builds and verification.

| Build | Role and evidence |
|---|---|
| Rust in Unreal · `claude/rust@1e453d02` | **[Req]** Active testing base. The latest handoff includes the shared conversation menu, the farm muster, meal talk, quarrel escalation, yielding and a mistimed-parry cost. Codex reproduced a lost pending greeting on reload and a rejected save from the previous format-3 build. The controller-first farm-to-tavern loop still needs live verification. [Review](reviews/2026-11-29_codex_rust_handoff_and_unpaid_work.md) |
| Rust group conversation · `a9a2c395` | **[Req]** Group speech and directed engagement share the conversation system. Claude reports that everyone present in the gathering hears, relevance affects retelling, and busy actors initiate less often. The prototype's reach and gathering behavior still need checks. [Builder handoff](proposals/2026-11-28_rust_faults_and_groups_package_for_codex.md) |
| C++ daily, minute, and city · `claude/city@6dc51b11` for city | **[Req]** Keep the city as a comparison. Earlier builds supply behavior and tests for routing, pair dialogue, workdays, movement, and the economy. |
| C++ practice yard · `b27821dc` baseline plus later local edits | **[Ass]** Older playable reference for directional combat, timing, inputs, binds, throws, and recovery. Section 9 distinguishes its rules and settings from Rust's. |
| MetaHuman city test · `claude/metahuman@8e96cf67` | **[Pos]** Presentation comparison for layered body and face motion and the cost of drawing many people. The final rig is open. |
| Fable browser one-shot · `73b1a969` | **[Ass]** Reference for staging requests, the tavern, and director view. Its witness, bakery, and reward faults limit the comparison. |

### Worked test day for Milestone 1

**[Pos]** Start both runs from the same saved farm morning. The crew assembles and hears one order. A hand works, collects the agreed pay, and can eat or visit the tavern. A worker tells the table what happened, and eligible listeners hear the answer to a follow-up question. In the matched case, interrupt the work or short-pay the hand. Follow one changed fact through what was worked, what is still owed, who witnessed it, what was said, and what another person chooses the next day. An unpaid amount or a changed decision should have a traceable cause.

**[Pos]** Repeat the same choices and timing under NPC and player control. Take over or release control during the shift, and save and resume while work or payment is pending. Check that time, goods, claims and stories carry forward once. Try a listener who was absent, then vary who hears the report. A separate quarrel or wolf encounter tests the same chain from fight outcome through witnesses and the next shift. Use a headless control and a normal-speed playthrough for Spencer's judgment. [Acceptance plan](proposals/2026-11-28_rust_catch_up_for_claude.md#shared-chains-of-actions-information-and-consequences)

## 3. Working rules and how anything new is checked

- **[Req]** One shared decision rule for all people; differences come from data (needs, traits, roles, relationships), never from code for a kind of person or place. Culture changes what fulfils people or what they accept (a warrior culture tolerates less fulfilment; a hobby can reduce interest in fighting).
- **[Req]** Every new mechanic shows: correctness, measured cost against the build before, and that it changes something meaningful. Behaviour tests need a **control run with the cause removed**.
- **[Req]** Every mechanic is a **switch, off by default**. Check 1: off is identical to before (same fingerprint). Check 2: on does the named thing, against a control. Check 3: Spencer reads it.
- **[Ass]** Lasting-effect checkpoints used by past plans: 35 days, 6 months, 1 year, 10 years, 100 years. Famine guardrail: deaths and departures over 448 days.
- **[Req]** Determinism: same inputs give the same world on any machine (integer maths, fixed step). Saving and reloading must be provable headless.
- **[Req]** Scale design: ambitious as possible, built so it can be scaled down if it breaks. Modular. Nothing should assume only one watched place (design for more than two; Emily + Spencer is the minimum, co-op not built).
- **[Req]** Spencer decides creative direction, lore and names (use placeholders). Provisional values may be tested without asking if labelled test settings.
- **[Req]** AI agreement is not verification; claims need runs. Never invent usage or performance numbers.
- **[Req]** **Check every new feature in the taverns too (Spencer, December 8, 2026).** Taverns are where many systems meet and clash, so a new feature is also run through a tavern evening, on and off, and the report says what changed in the room: who came, what was said, what the business earned. If the tavern no longer makes sense with the feature, the tavern is changed.
- **[Req]** Revisit relevant older ideas when planning each milestone. Use them to check what current systems will need to support at larger scales, and revise the ideas as the simulation teaches us more. [Historical design and feature discussions](archive/unreal-simulation-game/README.md)

## 4. Conversation (the backbone)

- **[Req]** Conversation comes from what actually happened in the simulation. No AI chat model: people and the player hold registered "tags" (accounts of what they know), and the player judges truth. Same system for the player and for residents.
- **[Req]** Group conversation: one shared conversation per gathering; attention levels full / half / ignore; speak to the group or to one person; turn to whoever speaks up; one answer heard by all; commands to a group; passing on seen/heard information. Work orders, pay, tavern ordering and quarrels are *things said in conversation*, not buttons. **[Pos]** Later: volume, overhearing, whispering, distortion.
- **[Req]** Two greetings: in passing (half attention, no conversation expected) and full attention (opens a conversation).
- **[Req]** Any actor may yield in a fight, including the player. How a quarrel climbs depends on traits and psychology.
- **[Ass]** Claude's 8-act model (from the Nov 23 proposal): greet, speak of their day, tell, ask, offer, give an opinion, emote, leave. Three dials per act: tone, what stands behind it (right, threat), and whether the speaker believes it (lying). Demand and threaten are an "ask with backing"; lying is a dial. One **reply rule** answers every act (trust in the teller, fit with what the hearer holds), never told whether the speaker is the player. Acts offered are those whose conditions hold; a resident chooses by weight, the player by hand; a new act appears wherever its conditions hold. Each exchange takes time; **patience** (liking, busyness, sociability) ends talks. Spencer's "eight acts" is Claude's arrangement of his examples; he named ask/demand/threaten separately.
- **[Req]** No hand-written dialogue tree. The player's dialogue screen may come early if easy and good, else later.
- **[Req]** Information model: *world truth*, *reports*, *beliefs*, *reputation*. Three separate judgements: **belief**, **caring**, **passing on**. Rumours can spread simply for being entertaining. What people answer comes from what they *think* is true. A crime with no witnesses has no social consequence but still produces community tension and grief; repeated thefts matter, one does not; repeated good things spread hope and attract money seekers, good and bad.
- **[Pos/Late]** Lying, investigation by guards, courts, if they grow naturally from the systems.
- **[Req]** Old-engine feature to keep: the player chooses how to greet/answer; a resident can wait for the player's answer (no answer reads as a slight). **[Req]** Reading someone before talking (busy, cold, fond, troubled). **[Req]** Talk over a meal.
- **[Req]** Not ported (Spencer agreed): needs standing still when steered; saving blocked while steered; player-only invites to games.
- **Not a port:** no old engine ever built a conversation of three or more; group talk is new design. First acceptance scenes: the morning meeting and the tavern table.

### Five questions about how information spreads

**[Req]** Track the difference between an event, what someone could learn about it, and what follows from their knowledge.

1. What actually happened in the world?
2. Who could perceive it, and what or whom could they identify?
3. What did someone say, and where did that account come from?
4. Who believes, cares about, or remembers it?
5. What do they tell or do next because of it?

**[Req]** Audibility determines what reaches someone. Engagement determines how they participate. Relevance, credibility, and personal stakes influence what they remember and pass on. A busy server may hear a story and return to work without retelling it. Several retellings of one account still trace to the same original source. **[Pos]** Distance, walls, volume, whispers and competing accounts can add further distinctions. [Spencer’s conversation direction](CONVERSATION_RECORD.md#half-and-full-attention-are-ways-of-engaging-what-sticks-is-relevance--november-28-2026)

## 5. Psychology and the body

- **[Req]** Combine the two better-food rules (`goodfood` and `dishes`). A meal can settle hunger now. What someone has been eating also affects how well fed they are, which can influence strength, motivation and mood. Food and cooking quality give a resident reasons to seek a tavern meal or a traveller reasons to spend more on supper. Keep the distinction simple. Detailed nutrient accounting is unnecessary. **[Pos]** The same distinction could matter to an army living on rations later. [Spencer’s food and travel answers](CONVERSATION_RECORD.md#well-fed-as-well-as-hungry-hundreds-of-settlements-the-king-makes-the-capital--november-30-2026-1551-mst) · [The two existing rules](reviews/2026-11-30_claude_merge_comparison_and_plan.md#ready-to-grow-what-i-would-put-in-place-before-adding-more-systems)
- **[Req]** Needs (what requires attention) differ from fulfilment (security, belonging, achievement, enjoyment), traits, values, goals/intentions, emotions/moodlets. Maximise causal richness, not the number of variables.
- **[Req]** Spencer wants "fulfilment" as a separate measure of all needs; curiosity and rebellion on exposure depend on it. Psychology is not finished.
- **[Req]** The body has costs and limits in two layers: below the limit, worry can drive skipped meals and overwork at a price (tired work yields less, illness, short temper); at the limit the body acts unasked (collapses to sleep, or eats if food is in reach). Nobody chooses death beside their own food but can be driven to the edge. This bleeds into combat willingness, travel willingness, romance and relationships.
- **[Req]** Memory of hardship persists (going hungry changes later behaviour, causes anxiety).
- **[Req]** Residents who take requests must feel they have skills and desire; the farmer with everything at home does not go to kill a monster. Lack of fulfilment can create a sense of adventure.
- **[Open]** Whether given traits (Crusader Kings style) are needed at all: decide by testing whether the world is interesting. Responsibilities (kid, job) shape a person.
- **[Req]** Fresh feelings sit beside lasting liking. **[Ass]** "Calling" and "desperation triggers" appear in Codex's psychology board.
- **[Pos]** A fight that follows someone back into ordinary life (missed shift, rival made) is "the best end-game goal"; must be built scalably.

## 6. Work, workspaces, institutions

- **[Req]** Spencer's top goal: **jobs become real workspaces, not timers**. Finding: jobs were fixed 2-hour timers; tavern guests found nobody serving 537 to 680 times in 28-day runs.
- **[Req]** **Tavern is the first real workspace**: multiple staff by settlement size; food via a real work process (nothing spawns); staff talk and sing while working; day and night shifts, runs late; the inn is all night; falling behind shows to guests, regulars tolerate it; tavern meal vs home meal; NPCs can quit and replacements must exist; fresher food = happier. Then farms, butcher, garden.
- **[Req]** **Taverns are dynamic businesses, not points of rules (Spencer, December 8, 2026):** a natural watering hole of the economy and a need of the psychology, designed fluidly as the game grows. People come because the tavern meets a need (rest, company, news), never because a rule sends them. **[Ass]** Claude's reading: a size formula only sets how a tavern starts; after that custom and coin decide whether it grows, shrinks, closes or gains a rival. Measurements: `tavern-layouts\uncertainties-2026-12-08\`.
- **[Req]** Workers talk and show emotion while working and can be interrupted (traveller, other NPC). Most chat mid-work unless stressed or behind.
- **[Ass]** The workday machine (Claude, Nov 25): tasks are data tables per workplace kind and season; one lead per workplace; a morning plan (repeats yesterday's unless something changed); each assignment is an **order heard as an event** (eavesdroppers hear it, it can be retold); each worker decides to follow or slack (respect, fear, liking, fulfilment); the lead may scold (an event that lowers liking and raises fear); goods come only from yielding tasks, so a missing hand leaves work undone. Steps A to D: tasks and plan; follow/slack; goods from tasks; tasks at their own spots. Open: who leads a big farm; family vs hired obedience.
- **[Req]** Routines preset by job/town/culture, known on hiring; morning meeting "listen up".
- **[Req]** Institutions: placed first, emergent later; they run on authority and needs; possible elections. Orders pass down chains by choice. Taxes and laws are a layer residents can use too. Job boards and requests: communities post needs (a bandit-harassed hamlet, someone wronged); requests can break laws through another mechanism; problems unfold slowly so the player can find them; other adventurers may solve them (competition).
- **[Req]** Actors carry groups with rank (household, workplace, later institutions).

### Recruiting and decisions in groups

- **[Req]** Use one recruiting process for group and institution needs. The group identifies what its work, goal, or mission calls for, finds people with suitable capabilities, and asks them to join. Each candidate decides whether to accept. A group can recruit for a function such as holding a position or protecting allies. A person's role can change with the group's needs and the person's skills, traits, gear, and circumstances.
- **[Pos]** An adventuring party could use the same process to seek a fighter who can hold the line, then invite a resident or the player to help with a task, quest, or dungeon.
- **[Req]** A group can share a goal, plan, or order. Each member keeps their own needs, moodlets, traits, and memories, and can obey, disobey, flee, or leave for their own reasons, including far from the player. Build and test this depth first. If a measured limit calls for grouping more of the work, preserve the individual decisions that can change what happens. **[Pos]** Reuse shared planning and consult personal history as it becomes relevant. Large battles and political movements are possible comparisons.

## 7. Economy and goods

- **[Req]** The economy serves stories. **[Req]** Pay, board and food are things said and handed over, not auto-deposits.
- **[Req]** A job is an agreement. Individual tasks may carry pay of their own. A resident can interrupt a delivery to fish and later continue the delivery under the original agreement. Changing their current activity preserves who is owed the goods and the agreed terms. Spencer, November 30, 2026. [Worked example and code review](reviews/2026-11-30_codex_contracts_and_latest_claude_branches.md)
- **[Req]** **Coin is physical**: someone holds it and hands it over; a worker collects pay at day's end; a small farm lead pays from available coin; a larger farm assigns a foreman or cashier. Same handover rule for drinks, goods, lost bets, for player and NPC alike.
- **[Ass]** Codex's proposal (Nov 26): an accepted agreement records parties, task, flat amount and when payment can be asked; the agreed terms, what happened, and the payer's judgement stay separate; coin has exactly one holder at a time; a refused or delayed payment keeps the claim; disputes become spoken, witnessed, retold events. First example: a hand does a small job for a set price, collects, spends on a drink; compare "genuinely unfinished" with "finished but payer refuses".
- **[Req]** Goods are held by people (carried goods); nothing spawns. **[Req]** Work can be paid in food and board. **[Req]** Residents decide return bans and workplace return themselves (Nov 26 plan).
- **[Req]** Supply and demand pull people back to work; shortages follow from real events (dead shopkeeper = shortage and looting; killed trader = missing goods; grief lowers work).
- **[Req]** No carrying limits yet; later rules on where an actor may go and take from, including knocking at a home and asking in.
- **[Req]** A worker who likes or respects the person responsible for their pay can choose to stay longer when pay is missed. Each missed payment still harms the relationship, with a smaller hit for a stronger tie and a larger one for a weak tie. Test the worker's choice alongside the employer's decision about retaining them when funds run short. [Spencer's direction](CONVERSATION_RECORD.md#missed-pay-and-workplace-loyalty--november-29-2026)
- **[Pos]** A spoken offer can extend wage debt into promises between actors. An employer can ask someone to keep working with pay deferred, or someone can ask for help as a favor. A request with an accepted task and reward can provide the foundation for a quest that a resident or player can offer or take. Preserve existing wages owed when discussing new work. The conditions for an informal favor and the point when an agreement appears as a quest are open. [Spencer's proposal](CONVERSATION_RECORD.md#spoken-promises-deferred-pay-and-quests--november-29-2026)

## 8. World, places, scale

- **[Req]** A layout tells a story. First walkable place is built where layout logic exists. A rule-made placeholder layout is fine; grown history (simulate settlement founding at 1000x pace) is **[Late]**.
- **[Ass]** Codex's 200-resident city template (Nov 24): city beside a river with a fishing landing; farm edge with bunkhouse, wood edge, poorer homes (work-seekers), market green (bakery, smithy, stalls), tavern, north/owner homes. One reachable minute world; a shared layout file; open ground routing. Keep one authoritative event timeline precise enough for conversations; outcomes must not depend on whether the player is near. Reusable template: food/material sources, households, occupations, employers, hiring places, routes, errands, meeting places.
- **[Req]** Target the playable game on an eight-core CPU in a PC otherwise comparable to Spencer’s. His 12-core machine is the development system. **10,000 NPCs is the minimum population goal.** Keep scaling beyond it as far as the world stays coherent and plays well, eventually across hundreds of settlements. Grow the first kingdom as its economy gives each place a reason to exist. Claude’s example of eight settlements and 1,200 people is a possible test size. Build at full depth and measure before simplifying. [Spencer’s clarification](CONVERSATION_RECORD.md#eight-core-gameplay-and-the-population-floor--november-30-2026)
- **Benchmark context.** The recorded 38,000-resident run advanced 400 settlements through seven game days in 2.12 seconds on the development PC, without graphics and with an hourly merchant. The eight-core gameplay target still needs a run combining the active Unreal view, travel and combat with the rest of the world advancing. [Original run and settings](reviews/2026-11-27_codex_rust_rebuild.md#what-i-ran) · [Settlement plan](proposals/2026-11-30_parallel_settlements_network.md)
- **Emily’s playtest PC.** Spencer wants the game playable on her machine and is open to lower visual settings. Her CPU, GPU, dedicated video memory, system RAM and usual play resolution are pending. **[Ass]** Compare the same saved market scene on both PCs at her resolution. Check frame times and whether she can still read faces and gestures as graphics quality comes down. [Spencer’s hardware direction](CONVERSATION_RECORD.md#eight-core-gameplay-and-the-population-floor--november-30-2026)
- **[Req]** Consequence ripples at all scales: butterfly effects through psychology and economy. A bounty on the player only if the deed is known. Combat is built in parallel; NPCs fight and die without the player; towns are not constantly brawling unless poverty-ridden.
- **[Req]** NPC kinds to eventually exist: adventurers, travellers, mercenaries, bandits, kings, inquisitors, guards. Monsters and roaming creatures change ecosystems (a dragon becomes the apex predator) but need not be intense; not built until the town slice works.
- **[Pos]** Other games from the same systems (colony game, top-down survival); spells that move time. No fast-forward for the player. Door kept open, nothing built.
- **[Open]** What happens when the player's character dies. Placeholder: knocked out, wakes having lost time and goods.

### The first kingdom and its roads

- **[Req]** Generate the land and resources first. Place a mine where there is ore, and give the blacksmith a real source of iron. Smelting could happen at the mine or support another settlement. Soil, forest, rivers and routes likewise explain what people produce, what they need from their neighbors, and where markets grow. The capital is where the king holds court. The court draws nobles, money and trade. A capital on a river can help downstream settlements grow, and another culture or landscape could produce a different pattern. **[Pos]** Simulating the founding of civilization and watching people settle the land themselves is a later idea. [Spencer’s answers to Claude](CONVERSATION_RECORD.md#well-fed-as-well-as-hungry-hundreds-of-settlements-the-king-makes-the-capital--november-30-2026-1551-mst)
- **[Req]** Roads and wilderness are places to play. A traveler who leaves a gate is the same person on the road and in the next town, with the same goods, coin, bodily needs, memories, relationships and news. Roadside meetings, talk and rest use the ordinary rules. What happens away from town can reach home with a returning traveler. **[Pos]** Wilderness journeys can eventually lead to dungeons with consequences for settlements. [Kingdom and travel plan](proposals/2026-11-30_parallel_settlements_network.md)
- **[Req]** Real settlements should run in parallel on ordinary hardware. Many places must share the available processor cores. Draw the area being viewed and let the wider world keep acting. The simulation can drive the player role as an NPC for testing. **[Pos]** On a quiet, unobserved road, some passing moods could be evaluated less often until a traveler meets someone or encounters danger. Keep effects that change the journey, such as a habitual drinker stopping to drink. **[Ass]** Claude proposes kingdom-wide identities first, then carrying a whole person across a gate, walking trade routes, generating the map and closing routes in turn to see which places depend on them. Worker scheduling and gate timing are implementation proposals. [Plan and proposed checks](proposals/2026-11-30_parallel_settlements_network.md)

## 9. Combat: rules and numbers

**Source and limits.** Numbers below were read from the C++ `fight/` yard (`fight/src/lw_fight.h`, `lw_fight.cpp`) and then checked line by line against the **Rust fight engine** (`rust/lw_fight/src/lib.rs` at commit 0315ad1d, the current test engine). **Every number is a test setting, not a design decision.** The parked `combat/` sketch is a never-compiled draft that conflicts with Spencer's direction; ignore it.

**Rust vs C++ yard (verified Nov 29):** the 10-weapon table, the four body presets, and every Tuning default listed in 9.3 are **identical** in Rust. Differences: (a) Rust adds **fear, rage, courage, temper** per fighter, brought in from the resident's life: force x (100 + rage/5 - fear/10)%, guard x (100 - rage/6)%; being hurt raises fear (injury x (120 - courage)/100) and rage (injury x temper/100); a landing blow calms the striker's fear; a fallen friend frightens teammates (+25 x (110 - courage)/100); a parry lowers fear by 8. The NPC routine's yield threshold rises with fear. (b) Rust has **no yardActions levels**: the greatsword +20 guard/parry leverage, grabs, throws, sword binds, ground roll and rise, and clashes are **not ported yet** (the Rust file says so). (c) Rust always uses the 720 ms light / 1150 ms heavy parry opening and always takes 40% of force off the parry-ed attacker's stability (no half for light). (d) Rust has a `feints` switch (default on): an AI feint cancels a windup after two-thirds if the target is guarding. (e) Rust is one crate for played exchanges and simulated bouts. Codex's Nov 28 review confirmed Claude's fixes for reachability, wolf identity and knockdown classification, and still reproduced a duplicate attack during an active bout and a duplicated settlement call (reviews/2026-11-28_codex_rust_combat_fixes.md).

### 9.1 What combat is (design level)
- **[Req]** Directional combat: guard side matters (left/right/top), timing matters, strength/dexterity/weapon matter, stamina and balance ("stability") matter. One system for every fighter: a player, villager, knight and wolf differ only in data (Body, Weapon) and who fills in the Input (controller, script, or one small decision routine).
- **[Req]** No unhittable moment in a dodge (dodge is fast movement only). Attackers do not take turns: blows landing in the same step are judged against the same moment. Locked-on attacks hit one target; unlocked swings sweep everyone within 60 degrees. A guard covers only the front.
- **[Req]** Armour stops injury readily but does nothing for balance. Health 0 means "cannot fight on" (not necessarily dead; death and non-lethal fists are a world-rules matter). Anyone can yield.
- **[Req]** Fighting arises inside the simulation (what is said/done); onlookers choose; local custom decides. The routine here sees only what is visible.

### 9.2 Engine facts
Integer-only; 60 steps a second; distance in mm, health/stamina/stability in hundredths; same inputs give the same fight (fingerprint). Per-fighter data 244 bytes. Arena half-width 20000 mm.

### 9.3 Tuning defaults (all test settings)
| Group | Values |
|---|---|
| Guard | generalGuard 25; directionalGuard 70; guardPerStr 6 (%/point over 10) |
| Parry | window parryMs 200; repress 500 ms (no hammering); cap = 40 + 3 x dex + 1 x str; attacker stability loss 40% of blow force; attacker stamina loss 20; opening after full parry: 700 ms (old) or, with sword binds on, 720 ms light / 1150 ms heavy |
| Force | impactPerStr 6 (%); exhausted: 70% force, 50% guard, 130% windup; exhausted until stamina back to 30% |
| Blocks | stamina 45% of blocked force; stability 15%; over-guard force costs stability at 150%; blockStun 300 ms light / 450 heavy; light blocked on matching guard adds 150 ms recoil |
| Hits | stability loss 60% of force at 80 kg (scaled 80/mass); stagger = 400 ms x clamp(force, 15, 45) / 30; guard-break stagger 800 ms; knocked down 1500 ms |
| Movement | dodge 300 ms, speed 9000, stamina 15; guard move 60%, windup 30%, locked 85%; turn 35%/step; cramped force 60% inside a long weapon's minReach |
| Arcs | locked attack and thrust: within 45 degrees (cos 707); sweep: 60 degrees (cos 500) |
| Recovery | stamina +20/s; stability +15/s; early-press buffer 200 ms |
| yardActions (C++ only) | 3 = grabs, throws, sword binds, ground roll/rise; 0 to 2 = older rule sets. Not in Rust. |

### 9.4 Formulas
- **Force of a blow** `Impact = T.impact x max(10, 100 + impactPerStr x weapon.strPct x (str - 10) / 100) / 100`, then x 70% if exhausted, **(Rust only: then x (100 + rage/5 - fear/10)%)**, then x weapon condition%.
- **Guard capacity** directional: `70 x weapon.guard/100`; general: `25 x (shield ? weapon.generalPct : min(generalPct, 100)) / 100`; greatsword gets +20 on directional when yardActions >= 2; all x `max(10, 100 + 6 x (str-10))/100`; x 50% if exhausted; **(Rust only: x (100 - rage/6)%)**; x condition% (shield's if a shield holds, else weapon's). A broken shield counts as no shield.
- **Parry capacity** `(40 + 3 x dex + 1 x str + leverage) x weapon.parryPct/100 x condition%` (leverage +20 for a greatsword at C++ yardActions >= 2; absent in Rust).
- **Contact resolution** (for each blow landing in the step):
  1. If the defender is ready and guarding with the blow in the arc: general guard by default; directional if locked on and facing the incoming side with capacity at least the general; **parry** if a fresh matching press landed within 200 ms.
  2. Parry, force <= cap: fully turned aside; attacker loses 40% of force in stability (half that for a light blow when yardActions >= 2), loses 20 stamina, and is staggered (opening ms above). Force > cap: the parry takes off its cap ("deflect") and the remainder meets the directional guard.
  3. Guard met: defender pays stamina 45% of force; if force <= cap it is a **block** (15% of force off stability, block stun); if force > cap it is a **guard break**: injury = (force over cap) through armour, stability = (15% of force + 150% of over-cap) x striker strength factor, 800 ms stagger.
  4. No guard: **hit**. Injury = force x pen% minus armour stopped; stability loss as in 9.3; stagger as above.
  5. Armour: stopped = min(force x pen/100, armourNow x weapon.armorPct/100); armourNow = armour x condition%.
  6. Health 0 = out; stability 0 = knocked down (or ground contact when binds are on).
  7. A blow that arrives while the target is mid-action in a clash can clash instead (both swinging at each other).
  8. A blow from behind is not guardable (guard arc is front only).
- **Wear**: weapons, shields, armour have toughness and condition (thousandths). Above half toughness: full effect; from half to 0 it falls evenly to "worn" (weapon/shield 75%, armour 50%); at 0 it is broken (weapon/shield 40%, armour 25%). Wear amounts are multiplied by quality ratio (a quality-20 weapon striking a quality-5 shield wears the shield 4x as fast and itself 1/4 as fast) and by `force x force / 40` (harder blows wear more than in proportion). Per point of force: blocking shield/weapon 15 (x200% if the guard broke); striking weapon 5 per point of force that met a guard; parrying weapon 3 per point turned aside; armour 10 per point of injury stopped (x150% vs blunt); striking weapon 8 per point stopped by armour (x200% for a cut, x50% for blunt).
- **Grabs and binds** (yardActions >= 2/3): grab lasts 1650 ms, throw 330 ms, ground roll 640, rise 570, ground contact 680; sword bind charge 400, bind 1750 ms, costing 16 stamina to start and 10 for a grab; the two-handed-sword case is in `TWO_HANDED_SWORD_TEST.md` (parried heavies rose from 2-4 to 26 in 50v50).
- **Targeting** (the NPC routine): every half second pick the enemy with the lowest score = distance (mm) + crowding (0) - threat (1000 if they are coming at me) - staying (0). These three numbers are per-person data, not rules. Measured: nearest-and-switch wins 68/100 against "staying"; numbers decide far more than choice method; about 40% of the time a chosen enemy cannot be reached (jostling).

### 9.5 Bodies (defaults)
| Body | Str | Dex | Mass | HP | Stam | Stab | Armour | Speed (mm/s) | Weapon |
|---|---|---|---|---|---|---|---|---|---|
| Villager | 10 | 10 | 80 | 100 | 100 | 100 | 0 | 3500 | sword |
| Knight | 15 | 13 | 105 | 110 | 110 | 120 | 50 | 3000 | sword |
| Wolf | 8 | 16 | 45 | 80 | 120 | 70 | 0 | 6500 | bite |
| Giant | 40 | 8 | 400 | 400 | 200 | 400 | 0 | 3000 | club |
Radius 350 mm (wolf 300, giant 700). Armour toughness 150. Quality 10 = ordinary.

### 9.6 Weapon table
Per technique: windup ms / recover ms / reach mm / force at str 10 / injuring % / stamina / armour % counted / sweep (1) or thrust (0) / minReach mm / kind. Per weapon: guard%, canGuard, generalGuard%, guard arc cos, parry%, strength%, move%, length, shield, toughness, shield toughness.

| Weapon | Light | Heavy | guard | gen | arc | parry | str% | move | tough/shield |
|---|---|---|---|---|---|---|---|---|---|
| Sword | 400/350/1100 f30 p100 s10 a100 sweep cut | 800/600/1200 f60 p100 s22 a100 sweep cut | 100 | 100 | 500 | 100 | 100 | 100 | 100 / 0 |
| Club | 450/400/900 f34 p50 s11 a100 sweep blunt | 850/650/1000 f70 p50 s24 a100 sweep blunt | 80 | 100 | 500 | 80 | 110 | 100 | 70 / 0 |
| Bite | 300/400/700 f26 p100 s8 thrust | 600/600/900 f45 p100 s16 thrust | 0 (no guard) | 100 | 500 | 0 | 100 | 100 | 0 |
| Sword + shield | 400/380/1000 f28 s10 sweep cut | 780/620/1100 f54 s22 sweep cut | 110 | 200 | 0 (shield arc) | 80 | 100 | 92 | 100 / 90 |
| Short spear + shield | 380/400/1500 f26 s10 a70 thrust, minReach 450 | 720/680/1750 f48 s22 a70 thrust, minReach 600 | 100 | 200 | 0 | 70 | 90 | 92 | 70 / 90 |
| Two-handed spear | 420/400/2100 f30 s11 a70 thrust minReach 700 | 700/600/1700 f44 p60 s20 a60 sweep blunt shaft minReach 300 | 90 | 100 | 500 | 100 | 120 | 95 | 70 / 0 |
| Greatsword | 560/480/1500 f44 s16 a100 sweep cut minReach 300 | 1000/800/1600 f86 s32 a100 sweep cut minReach 400 | 100 | 100 | 500 | 90 | 150 | 88 | 120 / 0 |
| Mace + shield | 450/420/850 f34 p85 s12 a40 sweep blunt | 820/680/950 f64 p85 s24 a40 sweep blunt | 100 | 200 | 0 | 70 | 110 | 92 | 140 / 90 |
| Dagger | 260/260/600 f18 s6 a80 thrust | 480/420/700 f32 s12 a60 thrust | 50 | 100 | 500 | 80 | 60 | 105 | 80 / 0 |
| Poleaxe | 480/450/2000 f32 s13 a70 thrust minReach 700 | 1050/850/1900 f95 s34 a50 sweep cut minReach 600 | 95 | 100 | 500 | 85 | 150 | 85 | 110 / 0 |

(Unlisted fields: p = injuring %, a = armour %; where omitted, p100 and a100.)

### 9.7 Measured results (old C++ yard, one seed or 50-200 fights; not Spencer-approved balance)
- 22 then 37 then 47 checks pass; combat alone scales to ~10,000 fighters at ~10.5 ms/step, ~1.6x real time headless on one core; 2,000 fighters ~0.77 ms/step. Cost grows faster than count above ~2,000 (not yet explained).
- In duels: villager v villager 25-25; knight v villager 50-0; wolf v villager 0-50 (wolf loses every time: a placeholder, not a creature design). The present numbers favour strength and armour heavily; whether that is wanted is Spencer's.
- Unreal matched the command line fingerprint at every count (20 to 10,000), so the rules are engine-independent.
- Not built: bows, lasting injuries, terrain/obstacles, friendly fire, tie to residents' minds (who saw it, what they feel, what a yielded person becomes).
- **[Pos]** Claude's suggestions never chosen: guards that give way by degrees; slower balance recovery under attack; broken shield meaning; an axe that breaks shields.
- **[Ass]** Timing study (Nov 26, example only): Preparation < 300 ms, Contact 300 to 339 ms, Recovery from 340 ms. A timing/animation idea, not rules.

### 9.8 Combat items from Codex's reference (LIVING_WORLD_DESIGN_CODEX.md, Nov 28)
- **[Req]** One original directional fight system for player, NPCs and creatures. Locked focus shows directions and a selected opponent, also with more than one attacker; unlocked combat gives mobility, broad defence and sweeps. Timing and spacing can let a skilled player beat someone stronger; strength, dexterity, equipment and learned techniques also change which options succeed.
- **[Req]** Keep contact, defence, stamina, stability, equipment and injury separate. Yield and "cannot continue" are different outcomes. Later outcomes: retreat, unconsciousness, capture, serious injury, death. Player death rules open.
- **[Req]** Yard decisions (Spencer, Nov 18): a defender can keep focus on one fighter and parry another within guard coverage; show the urgent incoming threat outside the lock; a light parry gives a short opening and a heavy parry a longer loss of balance; a feint has a visible preparation and cancel; a sword bind can be steered and interrupted; a held grab gives time to aim the throw; a timed roll helps a downed fighter recover.
- **[Req]** World connection: finish the encounter with the original opponent, settle it once, let knockdown recover, keep the wound and who saw it; the injured miss work or seek treatment; witnesses tell others.
- **[Ass]** Rust timing example: sword windup 400 ms, contact at 416 ms; wrong-side general guard takes 22 of 26 impact leaving 4 injury; press within the final 200 ms parries.

### 9.9 Training, judgment and shared psychology

- **[Req]** General intelligence helps a fighter weigh risk and find a plan. Combat training helps them recognize openings and use learned techniques. Strength, dexterity, and gear affect execution and impact. Better decisions and timing should give a physically weaker fighter a credible chance against a stronger, better-equipped opponent.
- **[Req]** Combat draws on the resident's ordinary psychology. Hunger, fatigue, existing moodlets, and traits can affect whether someone escalates, stands, or retreats. A frightened fighter who judges the odds poor might still obey an order and look for a way through. What happens in the fight can affect the same resident afterward.
- **[Pos]** An early rules test could compare the same matchup while changing training, judgment, or a starting moodlet one at a time. Follow what the fighter recognizes, chooses, and manages to do against the same armor.
- **[Req]** Readable combat animation is longer-term work. Training should show in posture and technique, from a messy swing to practiced form. Physical stats can affect the speed of execution and the impact, with visible contact aligned to the rules. Use the For Honor timing and motion study as a reference for Living World's own system. [Combat timing handoff](research_notes/2026-11-26_combat_timing_handoff_for_claude.md)

## 10. Presentation and art

- **[Req]** Current plan: the Rust simulation drives a separate Unreal viewer. Motion gives the player evidence: walking, working, carrying and talking overlap; a server can acknowledge someone with hands still on the task; hits, blocks, feints and weapon breaks need visible and audible outcomes. Preserve hand/tool contact while adding gesture and gait. Spencer and Emily shape the art; current Blender rig and MetaHuman are comparison sources; final rig, stylised vs MetaHuman, crowd costs are open. **[Req]** Residents react animated by moodlets; the player can walk the hamlet and follow drama.
- **[Ass]** There are no fighting animations; the old yard bent the mannequin's body by code. Emily's villager guide and art rundown (EMILY_VILLAGER_GUIDE.md, EMILY_ART_RUNDOWN.md) were not fully read for this brief.
- **[Pos]** Later: an AI that generates assets from Spencer's and Emily's designs.

### Time, saving, Lore Engine (from Codex's reference)
- **[Req]** The simulation owns time, property, work, injuries, relationships and events; Unreal supplies controls and makes results readable. A save must continue an unfinished shift, journey, promise or conversation with the same people and pending consequences. Taking or releasing control mid-action must leave the situation intact (completed work, used ingredients, pay owed follow the actor).
- **[Open]** Normal time ratio, long-distance pacing, supported save transitions, co-op pause rules. Co-op eventually: one continuing world, multiple viewpoints, different knowledge each.
- **[Pos]** **Lore Engine**: offline authoring of geography, timeline, people, groups, histories and starting rules; Spencer's preferred flow starts from an event on the timeline; collaborators could own parts of the world with AI flagging continuity conflicts; the approved start state is handed to the simulation. The simulation owns what happens; a narrative layer presents events and opportunities. Grounded fantasy with occasional magic. Specific lore, magic rules and tooling open.
- **[Ass]** Big headless throughput figures do not prove a richer connected world with combat, crowds and animation can be played at that scale.

## 11. Differences between Claude's and Codex's Rust catch-up lists
Codex's 16 rows cover asking, telling, orders and pay, table service, save in Unreal, travel, the yard's grabs/throws/binds, witnessing. Added by Claude and answered by Spencer on Nov 28: greeting choice and two greetings; attention read before talking; talk over a meal; the quarrel ladder (demand apology, threaten, blows; nobody dies); yield for the player; the player's pack and access rules. Rows Claude's sweep did not reach: shared craft, visible goods, walls/distance for hearing, routing over open ground, production chains, odd jobs and notices, motion, test fixtures.

## 12. Conflicts and open questions (for Spencer to decide)

**Conflicts found between documents**
1. **Rust vs Unreal/C++.** DESIGN_BRIEF.md and older files say the Unreal/C++ city; the Nov 28 direction says Rust is the one engine. Superseded for the testing base. The old brief remains a source for the original direction.
2. **Combat numbers.** `fight/README.md` first table says a general guard stops 35 and a heavy 60; the header says 25 and the weapon table gives the sword heavy 60. The header is used here. The README is partly outdated.
3. **`combat/` vs `fight/` vs Rust.** The old sketch is parked and known wrong. Rust copies the yard's numbers exactly and adds fear/rage; grabs, binds, clashes and ground recovery are still to port.
3b. **Mistimed parry.** **[Req]** Spencer, Nov 30: a missed-timing parry should be punished, with a bit of damage even if only half, "because you are still trying to deflect the blow". Earlier (Nov 28) he said a cost is wanted but basic is fine for now. Codex's Nov 28 timing study showed an early press just falls back to a plain block; the Nov 29 Rust handoff mentions a mistimed-parry cost, whose exact rule has not been checked here. Decided in principle (coordinator, Dec 1): some damage, about half; being built by the combat thread on branch o7ltp5.
3c. **Gear wear.** Spencer expects gear to last through an ordinary fight; wear numbers are test settings and a blade breaking mid-clash let the opposing swing continue to a hit (a yard observation). Weapon switching mid-fight and weapon condition belonging to the carried item across fights are open.
3d. **Hearing.** The first group-talk slice has busy listeners catching roughly half the lines (a historical test value); Spencer split audibility, engagement and importance. Claude reports the old half-listener rule was replaced at `a9a2c395`. Geometry, hearing range and memory tuning are open.
4. **Pay.** The running engine pays by minutes worked; the Nov 26 plan pays by flat agreed amount on completed work. Spencer's direction is contract-style and physical coin. Which wins for existing farms?
5. **Household money.** Pooled household coin today vs physical carried coin. Spencer has not said whether pay deposited at home is voluntary or automatic.
6. **Health 0.** Fight README says "cannot fight on", not dead. Spencer: fists non-lethal for now. When does death enter?
7. **Conversation priority.** Earlier notes called conversation bloated and deferred; Nov 28 makes it the backbone. Superseded.
8. **Player vs god.** Resident view hides numbers; director view shows minds. Not a real conflict if the view switch is explicit; confirm.
9. **Scale figures.** Spencer’s target is at least 10,000 NPCs. Older notes cite a 38,000-person Rust regional run and about 15 seconds for a 1,000-person year in the older headless C++ engine. Those runs covered different workloads. Cost with connected travelers and local play remains open. [First kingdom and its roads](#the-first-kingdom-and-its-roads)

**Open questions**
- First evening playable: Emily's town life, or travelling? (unanswered since Nov 26)
- Are given traits needed? (test-decided)
- Death of the player's character.
- Who leads a large farm; do children of the owner follow orders like hands?
- Do wolves and animals get a real design before the town slice?
- Does Spencer want combat balance changed (knights never lose to villagers)?
- Which old-engine features are intentionally dropped beyond the three player-only habits?

## 13. Source index (so Codex can verify)

| Section | Main sources |
|---|---|
| 1 Dream | PROJECT_UNDERSTANDING.md (sections 1 to 12); CONVERSATION_RECORD.md; DESIGN_BRIEF.md (1 to 3, v0.4.0); memory notes from Nov 26 |
| 2 Engine direction | CONVERSATION_RECORD.md (Nov 28); proposals/2026-11-28_rust_catch_up_for_claude.md; proposals/2026-11-28_claude_feature_list_vs_codex.md; reviews/2026-11-27_codex_rust_direction.md; proposals/2026-11-27_codex_one_engine_after_fable.md; reviews/2026-11-26_codex_whole_game_direction.md |
| 3 Rules | CLAUDE.md; AGENTS.md; DESIGN_BRIEF.md v0.3.9 to v0.4.1; proposals/2026-11-21_how_new_systems_are_checked.md |
| 4 Conversation | proposals/2026-11-23_conversation_system_one_set_of_acts.md; _full_concept.md; 2026-11-24_plan_conversation_city_and_world.md; WORK_BOARD_CONVERSATION.md (skimmed); 2026-11-21_news_tags_needs_and_moodlets.md (skimmed) |
| 5 Psychology | NPC_PSYCHOLOGY_AND_DEVELOPMENT_PIPELINE.md; DESIGN_PHILOSOPHY_AND_FUTURE_FEATURES.md (entries 3 to 4; 5 to 11 skimmed); WORK_BOARD_PSYCHOLOGY.md |
| 6 Work | proposals/2026-11-25_workday_and_morning_orders_plan.md; 2026-11-22_shop_roles_and_market_hours.md (skimmed); tavern study (artifact link in memory) |
| 7 Economy | proposals/2026-11-26_codex_physical_coin_and_payment.md; 2026-11-26_npc_decided_return_bans_and_physical_pay.md; 2026-11-24_goods_held_by_a_person_plan.md; 2026-11-23_work_paid_in_food_and_board.md; WORK_BOARD_ECONOMY.md |
| 8 World | proposals/2026-11-24_codex_small_city_template.md; 2026-11-22_a_map_that_makes_sense.md; 2026-11-24_merge_old_engine_into_talk_engine.md; reviews/2026-11-21_codex_lore_engine_and_maps.md; FUTURE_SYSTEMS_AND_IDEAS.md |
| 9 Combat | rust/lw_fight/src/lib.rs @0315ad1d (verified against); LIVING_WORLD_DESIGN_CODEX.md (Codex's Nov 28 reference; its sections on time, bodies, conversation, work, places, combat, art, scale, builds and its Claude-comparison table); fight/src/lw_fight.h, lw_fight.cpp, fight_gear.cpp (source of the numbers); fight/README.md; GEAR_AND_STRENGTH_REPORT.md; NPC_TARGETING_REPORT.md; TWO_HANDED_SWORD_TEST.md; YARD_RULES_REPORT.md; combat/README.md (parked); reviews/2026-11-15_codex_combat_vision_handoff.md; research_notes/2026-11-26_combat_timing_handoff_for_claude.md; reviews/2026-11-19_codex_score_based_capabilities.md; reviews/2026-11-28_codex_rust_combat_fixes.md |

**Codex's own overview** `LIVING_WORLD_DESIGN_CODEX.md` (Nov 28) was read late and mainly for combat, builds, time/saving and Lore Engine; sections on bodies, conversation, work and places were only skimmed and their content here comes from the original sources. Codex should compare it with this file section by section.
**Deliberately not read:** WORK_BOARD.md (673 KB, history), STATUS.md, REVIEW_NOTES.md, AGENT_OPINIONS.md, run reports, diaries, `experiments/`, `results/`, RESEARCH_NOTES_2026-11-15_SCALE.md.
**Staged but only skimmed or unread:** FEATURE_GUIDE_COMPARISON.md, READING_SPENCER.md, EMILY_VILLAGER_GUIDE.md, EMILY_ART_RUNDOWN.md, reviews/2026-11-18_codex_project_roles_and_roadmap.md, reviews/2026-11-27_codex_rust_rebuild.md, proposals/2026-11-27_rust_play_and_parity_package_for_codex.md, reviews/2026-11-28_codex_rust_player_autonomy.md, several Nov 20 to 23 proposals (more_ways_to_live, evolving_the_minute_world, household_plans_and_money, local_and_distant_interruptions, diary_findings_reputation_and_accounts, player_perspective_testing), reviews of Nov 22 to 26. CASE_STUDIES.md, CODEX_AUDIT_PACKAGE.md, EXPERIMENT_REPORT.md, IMPLEMENTATION_REVIEW.md, PHASE_A1_SOCIAL_INTERACTION_REPORT.md, FOOD_CYCLE_SPEC.md and NPC_SIMULATION_SPEC.md (old experiment reports, not read). Rust DESIGN.md and the Rust combat timing study were not read; only the fight crate was.

**Earlier design talks and Codex's reviews** (link added by Claude, November 30, 2026; nothing above changed). The older project's design chats, drafts and ideas, archived by Codex, start at the [historical archive](archive/unreal-simulation-game/README.md), which maps future features to their sources; the [24 design chats](archive/unreal-simulation-game/conversations/README.md) are listed on their own. Every independent review, Codex's included (files named `YYYY-MM-DD_codex_<subject>.md`), is in [reviews/](reviews/README.md).
