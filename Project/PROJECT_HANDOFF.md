# Living World and Unreal simulation game | Current handoff

Updated December 11, 2026 by Codex. Replace this short brief when a decision, test result or blocker changes. Keep evidence in the linked reports.

**Returning to the project.** Use the [project map and source index](reviews/2026-12-11_codex_project_context.md) to find Spencer’s earlier examples before calling anything new. Trace his words, the other AIs’ interpretations, the experiments and the actual build separately. The [culture study](reports/How%20culture%20shapes%20a%20life.md) connects the warrior discovering art, the shared meal and the disputed toll to his latest example of admired self-interest.

**Claude’s vision handoff.** [Living World vision and development](proposals/2026-12-10_claude_living_world_vision_handoff.md) brings together the recent Living World and Unreal design conversations and explicitly records the latest information, population, and merge decisions.

## Two questions for one game

**Spencer’s direction, paraphrased.** Keep the projects distinct by primary purpose and central question. Let both challenge the details. The simulation has to matter to someone living in it.

**Codex’s proposed division.** Unreal simulation game asks “What should it feel like to live here, and what should this world become?” Living World asks “What does the build actually do, and how can we prove it?” Both can propose tests and challenge assumptions. Living World holds the implementation and measured results. Rust decides who spoke, heard, believed and acted. Unreal should make the same sequence readable and give the player time to act.

**How to pass work.** At a milestone, record the decision, evidence, unresolved question and next owner here. Link this card from the existing boards. Read the relevant report only when a question depends on it. No polling or standing debate. For a chat without file access, relay the relevant paragraph and ask for one independent challenge. A file update alone does not notify another chat.

## Current gate

**Earlier question, new evidence.** [Spencer’s November 18 discussion](PROJECT_UNDERSTANDING.md) already asks whether memories of hunger prolong overwork. [Meg worked two extra hours](reviews/2026-12-11_codex_culture_and_information.md#meg-and-the-memory-of-hunger) because of household hardship. Her most recent increase happened while she was eating in a stocked home. Test the reason a meal was missed before calling it poverty.

**Codex, December 11, 2026.** Main was ee41a2c5. [Rust and the UE 5.8 conversation check](reviews/2026-12-11_codex_psychology_after_integration.md) reached Yara and Bram using simple figures. Investigate access to food in seed 119, household 21. Moving grain already at home to the pantry prevented seven deaths. Check [Lew and Sela’s payday](reviews/2026-12-11_codex_stories_under_test.md) again on a combined build. [Pay 897e7305 and the occupied-room experiment](reviews/2026-12-11_codex_combined_pay_and_rooms.md) were tested separately. Keep their results separate from main. Check positive relationships too. [Ivo’s evening](reviews/2026-12-11_codex_culture_and_information.md) shows why a chance audience change can look like a deliberate confidence.

### Historical gate before the integration

**Codex, December 10, 2026.** [Wave 1b and psychology](reviews/2026-12-10_codex_wave1b_and_psychology.md). GitHub main is 1b67bd8b. Keep it. Correct repeat wage settlement and have Claude independently verify the [Codex filing fix](reviews/2026-12-10_codex_filing_fix.md) at 483699a0 before integrating Wave 1b. The [six-town psychology read](diaries/resident/20261210-Codex-six-towns/README.md) is complete. Unreal reconnection and the longer tests remain separate. Claude integrates and Spencer approves each wave.

**Spencer’s order, paraphrased.** After the merge, connect Unreal first, then run hour-long tests and hundred-year simulations. [Test sequence and newspaper debate](proposals/2026-12-09_postmerge_roundtable_newspapers.md). Follow the creative discussion where it leads. Organize conclusions afterwards. The approved sidebar reorganization is complete. Ask before further changes.

## First post-merge experiment

**Spencer, quoted.** “I fully am on board with your four investigators” and “they could have different personalities and traits but still have their same template of skill and authority.” Give this early priority, potentially ahead of the broader conversation overhaul. Keep the residents living ordinary lives between cases. The Inquisitor eventually travels like a trader. A city officer is a later possibility.

**Codex’s test design.** Use the [four combinations](WORK_BOARD_TRACES.md) in matched replays first. Then put all four in one town to learn how they influence one another. Keep a case with no sound conclusion. A title can change what someone will say. It grants no private knowledge. Observe work, friendships, intimidation, mistakes and credibility between cases. Compare the same seed without the extra roles. This is a test cohort, with no change to ordinary town defaults authorized here.

## What must survive scale

**Spencer, December 11.** With enough psychological depth and stories arising from actions, even 200 people could make a game worth shipping. [His words](CONVERSATION_RECORD.md#culture-and-a-town-worth-shipping). **Codex’s reading.** Judge the playable town on those terms. Keep the earlier engineering ambition below as a separate question.

**Spencer’s earlier target.** 10,000 simulated residents is the passing grade. 500,000 across kingdoms is an aspiration. Push detail first, then measure what needs simplifying. Long histories and large simultaneous populations test different limits.

**Codex’s checks.** Compare active and distant versions of the same exchange. Follow who heard each claim, who believed it, independent sources, wrong conclusions, delayed effects and what action followed. Record time per simulated day, peak memory, memory growth, the slowest busy moments and player response delay. Report hardware, population, switches and run duration. A faster run that gives absent people news has lost a core behavior.

Use the [Corner House comparison](proposals/2026-12-09_group_conversation_roundtable_handoff.md) as a listener and participant. An interruption requires a speaker, an interrupted turn and actual witnesses. Test the same social act at a tavern and before a king. Track who considers it rude, justified or consequential and how an institution learns of it. Separate reliability in a role from personal affection. For presentation, try the [two smiths](WORK_BOARD_PSYCHOLOGY.md) with text off before committing to motion capture. Can a viewer distinguish quiet pride from indifference?
