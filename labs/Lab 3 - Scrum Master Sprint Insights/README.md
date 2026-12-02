# Lab 3: Scrum Master, Sprint Insights

| | |
|---|---|
| **Module** | 3. AI for Scrum Masters / Agile Coaches |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | **Scrum Master.** Pick a new person to be SM for this lab. The SM facilitates every step. |
| **Tools** | ChatGPT desktop app, Codex in the ChatGPT desktop app, Excel and Word on the web with Copilot |

## The situation

The FreshCart team keeps missing what it plans. The driver app handoff story has carried over sprint after sprint. Finished work waits weeks for release approval. Sprint Review is on Friday.

As the Scrum Master, you will use AI to find out what is really going on, help the team improve, and make the case to leadership. AI does the heavy lifting. People make the calls.

**What you will build**

- Sprint metrics for 5 sprints, checked by hand
- Retro themes and 3 improvement actions, from anonymized notes
- A coaching approach for one team member, in a stance you chose
- A one-page proposal to leadership and a team AI working agreement in Word
- A Sprint 5 review summary made with your Lab 1 `status-report` skill
- One AI output that went too far, rewritten

## Objectives

By the end of this lab you will be able to:

- **Calculate** velocity, carryover, and at-risk items with Copilot and **check** the numbers.
- **Anonymize** retro notes before using AI and **turn** themes into actions.
- **Choose** a Scrum Master stance and **prepare** a coaching approach with AI.
- **Draft** a leadership proposal to remove an organizational impediment.
- **Reuse** a skill to produce a sprint review summary.
- **Spot** AI output that goes too far and **rewrite** it.

## Before you start

**Accounts**

- ChatGPT account
- Microsoft 365 work account

**Files** in `C:\LabFiles\Lab Materials`

- `FreshCart-Sprints.xlsx`
- `Retro-Notes.txt`
- `Coaching-Cards.md`
- `Release-Impediment-Brief.docx`

**From Lab 1**

- Your `Documents\lab1` folder with the `status-report` skill. The SM uses their own copy.

**You write most of the prompts.** Many tasks give you a goal and what good looks like. Write the prompt in your own words. If you get stuck, open the example prompt under it.

**How this lab flows.** You work in one place at a time.

| Step | Where |
|---|---|
| 3.1 | Excel for the web |
| 3.2 and 3.3 | Notepad, then the ChatGPT desktop app |
| 3.4 | Word for the web |
| 3.5 | Codex in the ChatGPT desktop app |
| 3.6 | Look back at what you made |

---

## Step 3.1: What does the data say?

> Covers: **AI tools for process and progress**

1. Open Edge or Chrome and go to **office.com > OneDrive**. Click **Upload > Files** and upload `C:\LabFiles\Lab Materials\FreshCart-Sprints.xlsx`.
2. Open it in Excel for the web. Look at the 3 sheets:
   - **Sprint History**: every item in Sprints 1 to 5 and what happened to it
   - **Work Items**: where each item stands now
   - **Sprints**: dates, sprint goals, and notes
3. On the **Home** tab, click **Copilot**. Choose **Allow editing** if you see it.

**Task 1: Build the sprint metrics**
> Velocity is the total story points the team finished in a sprint, and story points are the team's size estimate for each item. Copilot can count the wrong rows, so check one sprint yourself.
4. Write a prompt for Copilot that builds a **Sprint Metrics** sheet from the Sprint History sheet. You want, for each sprint: points planned, points added mid-sprint, points completed (velocity), items and points carried over, and the percent of the plan completed. Add the average velocity and a chart.

   **Good looks like:** one row for each of Sprints 1 to 5. Completed points count only items whose **Outcome** is Done. Planned points leave out items added mid-sprint. Blank Story Points are listed, not guessed.

   <details>
   <summary>Example prompt</summary>

   ```text
   Using the Sprint History sheet, create a new sheet named Sprint Metrics with one row per sprint (Sprint 1 to Sprint 5) and these columns:
   - Planned Points: sum of Story Points where Added Mid-Sprint is No
   - Added Mid-Sprint Points: sum of Story Points where Added Mid-Sprint is Yes
   - Completed Points (Velocity): sum of Story Points where Outcome is Done
   - Carried Over Items: count where Outcome is Carried Over
   - Carried Over Points: sum of Story Points where Outcome is Carried Over
   - Percent of Plan Completed: Completed Points divided by Planned Points

   Below the table, add the average velocity for all 5 sprints and for the last 3 sprints. Add a column chart of Completed Points by sprint. Treat blank Story Points as 0 and list any blank ones under the chart.
   ```

   </details>

**Task 2: Find what is at risk**

5. Write a second prompt that adds an **At-Risk Items** section, using the Work Items sheet.

   **Good looks like:** it lists items that are not finished, items carried over 2 or more times, and items with no Story Points, with a short reason for each.

   <details>
   <summary>Example prompt</summary>

   ```text
   Using the Work Items sheet, add a section to Sprint Metrics named At-Risk Items. List every item that is not Closed or Removed, every item with Times Carried Over of 2 or more, and every item with blank Story Points. Give the reason each one is at risk.
   ```

   </details>

**Check it**

6. Pick one sprint. Filter the **Sprint History** sheet to that sprint and add up the Done points yourself. Does it match Copilot? If not, ask Copilot to show the formula it used.
7. Look at planned points next to completed points. What pattern do you see? Which sprint went badly? Read the **Notes** column on the **Sprints** sheet to learn why.

**Expected result:** Velocity is 25, 29, 14, 26, 26 for Sprints 1 to 5, an average of 24. The team plans about 39 to 40 points but finishes about 24. Sprint 3 went badly. The at-risk list includes **Driver app handoff integration**, carried over 3 times.

> **Why this matters:** Copilot can do the math fast, but it can also misread a column. Checking one sprint by hand is quick and tells you if you can trust the rest.

---

## Step 3.2: What does the team say?

> Covers: **AI tools for process and progress** (retrospective)

**Anonymize first**

Never put real names into an AI tool. Remove them before ChatGPT sees anything.

1. Copy `C:\LabFiles\Lab Materials\Retro-Notes.txt` to your `Documents` folder. Open the copy in Notepad.
2. Delete the **Facilitator** and **Attendees** lines in both retros.
3. Press **Ctrl+H** to open **Replace**. Replace each name with a role. Click **Replace All** each time.

   | Find | Replace with |
   |---|---|
   | Priya | Dev 1 |
   | Marcus | Dev 2 |
   | Elena | Dev 3 |
   | Tom | Dev 4 |
   | Aisha | Dev 5 |
   | Jordan | the sponsor |

4. Press **Ctrl+F** and search for each name again to make sure none are left. Save the file.

**Task 3: Find the themes and actions**

5. Open the **ChatGPT** desktop app and click **New chat**. Click **+** and add your anonymized `Retro-Notes.txt`.
6. Write a prompt that groups the notes into themes and proposes improvement actions.

   **Good looks like:** 4 to 6 themes. Each theme says if it got better or worse from the first retro to the second. 3 actions, each with an owner role (not a person) and something the team can finish in one sprint.

   <details>
   <summary>Example prompt</summary>

   ```text
   The attached file has anonymized sticky notes from two retrospectives of a Scrum team. Group the notes into 4 to 6 themes. For each theme, list the notes that belong to it and say if it got better or worse from the first retro to the second. Then propose 3 improvement actions in a table with these columns: Action, Owner role (not a person), Done when. Each action must be something the team can finish in one sprint.
   ```

   </details>

7. As a team, agree on the 3 actions. Change any that are vague. The SM facilitates, so everyone gets a say.

**Expected result:** The retro notes have no names. ChatGPT found themes such as slow code reviews, overplanning, interruptions and blocked work, and release delays. Your team agreed on 3 actions, each with an owner role and a clear "done when".

---

## Step 3.3: Help one person grow

> Covers: **Scrum Master accountabilities and stances** and **AI tools for guidance and growth**

Your at-risk list showed the driver app handoff stuck for 3 sprints. The senior developer who owns it is resisting help.

1. Open `Coaching-Cards.md` and read **Card 1: A senior developer resists pairing**. The card has no names, so it is safe to share with AI.
2. Read the stances. As a team, pick the **one** you think fits this situation best.

   | Stance | The SM... |
   |---|---|
   | Teacher | Explains Scrum rules and why they exist |
   | Mentor | Shares their own experience and advice |
   | Coach | Asks questions so people find their own answer |
   | Facilitator | Runs events and conversations so everyone takes part |
   | Impediment remover | Clears blockers the team cannot clear alone |
   | Change agent | Helps the wider organization work in a new way |

3. In ChatGPT, click **New chat**. Click **+** and add `Coaching-Cards.md`. Copy this prompt, type your stance where it says `[stance]`, and press **Enter**.

   ```text
   I am the Scrum Master of the FreshCart team. Read Card 1 in the attached file. Using the [stance] stance, help me prepare for a one-on-one with the senior developer:
   1. What I will say or do, in the style of that stance
   2. 5 open questions I could ask. No yes or no questions, and none that hint at the answer.
   3. A 2-week growth plan with 3 small steps, each with a way to know it worked
   4. Two things I should not say
   ```

4. Read it as a team. Would you say this to a colleague? Does anything label their personality or force them to change?
5. Try one more stance. Type `Rewrite this using the Coach stance` (or any other stance). Which approach would help the developer more, and why?

**Expected result:** A coaching approach in the stance your team chose, and a second one to compare. The team can explain why it picked its stance, and that a good SM moves between stances.

---

## Step 3.4: Fix the system

> Covers: **AI tools for transformation and advocacy**

Some problems a team cannot fix alone. Finished work waits about 2 weeks for release approval, and only leadership can change that.

1. Go to **office.com > OneDrive**. Click **Upload > Files** and upload `C:\LabFiles\Lab Materials\Release-Impediment-Brief.docx`. Open it in Word for the web.
2. On the **Home** tab, click **Copilot**. Choose **Allow editing** if you see it.

**Task 4: Write the proposal**

3. Write a prompt that turns the brief into a one-page proposal from the Scrum Master to Jordan Avery, VP of Digital, to take to the CIO.

   **Good looks like:** it goes on a new page at the end, so the brief stays above for checking. It fits on one page. It covers the problem, what it costs, what you propose, what the approval board keeps, and the ask. It uses only facts and numbers from the brief. It is respectful toward the approval board.

   <details>
   <summary>Example prompt</summary>

   ```text
   On a new page at the end of this document, write a one-page proposal from the FreshCart Scrum Master to Jordan Avery, VP of Digital, to take to the CIO. Use these headings: The problem, What it costs us, What we propose, What the CAB keeps, The ask. Use only facts and numbers from the brief above. Keep a respectful tone toward the CAB.
   ```

   </details>

4. Read it as a team. Check every number against the brief above it.

**Task 5: Write the team AI working agreement**

5. Write a prompt that adds a **FreshCart Team AI Working Agreement** on another new page.

   **Good looks like:** about 6 short rules. They cover human review of all AI output, no customer or personal data in AI tools, no AI metrics used to judge individuals, AI does not replace Scrum events or conversations, checking facts and numbers, and saying when content is AI-assisted.

   <details>
   <summary>Example prompt</summary>

   ```text
   On a new page, add a section titled FreshCart Team AI Working Agreement. Write 6 short rules for how our Scrum team uses AI tools. Cover: human review of all AI output, no customer or personal data in AI tools, no AI metrics used to judge individuals, AI does not replace our Scrum events or conversations, verify facts and numbers, and say when content is AI-assisted.
   ```

   </details>

6. Compare the rules with your 3 AI principles from Lab 1. Merge them. Edit the rules until everyone agrees.

**Expected result:** A one-page proposal with only real numbers from the brief, for example an average wait of about 14 days. A team AI working agreement that everyone agrees to.

---

## Step 3.5: The sprint review summary

> Covers: **AI tools for process and progress**

Your `status-report` skill from Lab 1 can write the Sprint 5 review summary straight from the sprint data. The SM does this on their own machine and shares their screen.

1. Copy `C:\LabFiles\Lab Materials\FreshCart-Sprints.xlsx` into your `Documents\lab1` folder.
2. Open the **ChatGPT** desktop app, choose **Codex**, and open your `lab1` project. Start a new thread.
3. Copy this prompt and press **Enter**. Codex may ask to run commands to read the Excel file and build the Word and Excel files. Approve each request.

   ```text
   $status-report Create the Sprint 5 review summary for Jordan Avery. Read FreshCart-Sprints.xlsx for the sprint metrics and at-risk items, and Status-Notes-Week2.md for this week's updates. Save it as sprint-5-review-summary.docx and sprint-5-review-summary.xlsx.
   ```

4. Compare the skill's velocity numbers with your **Sprint Metrics** sheet from step 3.1. Two different AI tools did the same math. Do they agree? If not, your hand check from 3.1 tells you which one is right.
5. In **OneDrive**, click **Upload > Files** and upload `sprint-5-review-summary.docx` and `sprint-5-review-summary.xlsx` from `Documents\lab1`. Open both. Is this ready to send to Jordan? What would you fix first?

**Expected result:** A Sprint 5 review summary in Word and Excel, in the same format as your Lab 1 reports. It shows velocity 26 and an average of 24, the handoff blocker, and the release delay. The week 2 notes say the handoff carried over a 4th time, but the sprint data says 3. A good summary flags that conflict.

---

## Step 3.6: When AI goes too far

> Covers: **Cautions for Scrum Masters**

1. Check your work from this lab for these 3 problems.

   | Caution | Check |
   |---|---|
   | **Names in AI tools** | Search your retro chat for any real name. |
   | **AI metrics used to judge individuals** | Did any output rank or compare people? The **Assignee** column in `FreshCart-Sprints.xlsx` makes this easy to do by mistake. |
   | **AI replacing facilitation** | Did the team just accept the AI's themes and actions without talking? |

2. Find **one AI output that went too far**. For example:
   - The coaching approach labels the developer's personality.
   - The retro themes blame one developer.
   - A chart or table shows points per person.
   - The proposal promises something the team cannot decide.
3. Fix it where it is. Ask the AI to rewrite it, or edit it yourself, so it is fair, based on facts, and leaves decisions to people.

**Expected result:** One AI output fixed. The team can say why the first version went too far.

---

## Step 3.7: Team share-out

The SM shares for the team.

- What does the sprint data say about this team? Which sprint went badly, and why?
- What are your 3 retro actions?
- Which stance did you choose for the senior developer, and why?
- What is the strongest rule in your AI working agreement?
- What AI output went too far, and how did you fix it?

---

## If you finish early

Pick **Card 2, 3, or 4** in `Coaching-Cards.md` and repeat step 3.3 with a different stance than you used for Card 1.

---

## Completion checklist

- [ ] Sprint Metrics sheet with velocity, carryover, and at-risk items
- [ ] One sprint checked by hand
- [ ] Retro notes anonymized before using AI
- [ ] Retro themes and 3 agreed actions
- [ ] Coaching approach in a chosen stance, and a second stance compared
- [ ] One-page leadership proposal in Word, with every number checked
- [ ] Team AI working agreement in Word
- [ ] `sprint-5-review-summary.docx` and `.xlsx` made with the `status-report` skill
- [ ] One AI output fixed

## Troubleshooting

| Problem | Try this |
|---|---|
| Copilot or ChatGPT did not do what I asked | Be specific. Name the sheet, the columns, and what each one should hold. If you are still stuck, open the example prompt. |
| Copilot puts numbers in the wrong column | Ask Copilot to show the formula it used. Check that it filtered on the **Outcome** column, not the **State** column. |
| Copilot is not on the Home tab | Make sure the file is in OneDrive, not opened from Downloads. Refresh the page. Ask your instructor to check your license. |
| I do not have the `status-report` skill | Ask a teammate to send you their `lab1\.agents\skills\status-report` folder, or copy it from a teammate's OneDrive. Put it in your `lab1\.agents\skills` folder and restart the ChatGPT app. |
| `$status-report` is not found | Make sure Codex is open on your `lab1` project. Type `/` and look for the skill in the list. |
| Codex says it cannot read the Excel file | Approve Codex's request to install `openpyxl`, or open a terminal and run `python -m pip install openpyxl`. Then run the prompt again. |
| Word Copilot made the proposal longer than one page | Ask Copilot: `Shorten the proposal to fit on one page. Keep all headings.` |
| A button or menu has moved | Look for the same word in the nearest menu or use the **Search** box at the top of Word or Excel. |
