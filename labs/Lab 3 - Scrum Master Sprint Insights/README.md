# Lab 3 : Scrum Master, Sprint Insights

| | |
|---|---|
| **Module** | 3. AI for Scrum Masters / Agile Coaches |
| **Time** | About 40 minutes |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | **Scrum Master.** Pick a new person to be SM for this lab. The SM facilitates every step. |
| **Tools** | ChatGPT desktop app, Excel and Word on the web with Copilot |

## The situation

The FreshCart team keeps missing what it plans. The driver app handoff story has carried over sprint after sprint. As the Scrum Master, you will use AI to find out what is going on, help the team improve, and agree on how the team uses AI. AI does the heavy lifting. People make the calls.

**What you will build**

- Sprint metrics for 5 sprints, with one sprint checked by hand
- Retro themes and 3 improvement actions, from anonymized notes
- A coaching approach in a stance you chose
- A team AI working agreement in Word (you use it in Lab 4)

**Files** in `C:\LabFiles\Lab Materials`

- `FreshCart-Sprints.xlsx`
- `Retro-Notes.txt`
- `Coaching-Cards.md`

---

## Step 3.1: What does the data say? (10 min)

1. Go to **office.com > OneDrive**. Click **Upload > Files** and upload `FreshCart-Sprints.xlsx`. Open it in Excel for the web.
2. On the **Home** tab, click **Copilot**. Choose **Allow editing** if you see it.
3. Copy this prompt and press **Enter**.

   ```text
   Using the Sprint History sheet, create a new sheet named Sprint Metrics with one row per sprint (Sprint 1 to Sprint 5) and these columns:
   - Planned Points: sum of Story Points where Added Mid-Sprint is No
   - Added Mid-Sprint Points: sum of Story Points where Added Mid-Sprint is Yes
   - Completed Points (Velocity): sum of Story Points where Outcome is Done
   - Carried Over Items: count where Outcome is Carried Over

   Below the table, add the average velocity and a column chart of Completed Points by sprint. Treat blank Story Points as 0 and list any blank ones under the chart.
   ```

4. **Check it.** Filter **Sprint History** to one sprint and add up the Done points yourself. Does it match?
5. Which sprint went badly? Read the **Notes** column on the **Sprints** sheet to see why.

**Expected result:** Velocity is 25, 29, 14, 26, 26, an average of 24. The team plans about 40 points but finishes about 24. Sprint 3 went badly.

> **Velocity** is the Story Points a team finishes in a sprint. Teams use it to plan how much to take on next time.

---

## Step 3.2: What does the team say? (10 min)

**Anonymize first.** Never put real names into an AI tool.

1. Copy `Retro-Notes.txt` to your `Documents` folder and open the copy in Notepad.
2. Delete the **Facilitator** and **Attendees** lines. Press **Ctrl+H** and replace each name: Priya, Marcus, Elena, Tom, Aisha become Dev 1 to Dev 5. Jordan becomes the sponsor. Save.
3. In ChatGPT, click **New chat**. Click **+**, add the file, and send this prompt.

   ```text
   The attached file has anonymized notes from two retrospectives. Group them into 4 to 6 themes and say if each got better or worse. Then propose 3 improvement actions in a table: Action, Owner role (not a person), Done when. Each must fit in one sprint.
   ```

4. As a team, pick the 3 actions you would really do. Change any that are vague.

**Expected result:** No names in the notes. Themes such as slow code reviews, overplanning, interruptions, and release delays. 3 agreed actions.

---

## Step 3.3: Help one person grow (8 min)

The senior developer who owns the stuck driver app handoff is resisting help.

1. Open `Coaching-Cards.md` and read **Card 1**.
2. As a team, pick **one** stance: Teacher, Mentor, Coach, Facilitator, Impediment remover, or Change agent.
3. In ChatGPT, click **New chat**, add `Coaching-Cards.md`, type your stance where it says `[stance]`, and send.

   ```text
   I am the Scrum Master. Read Card 1 in the attached file. Using the [stance] stance, give me what I will say, 5 open questions, and two things I should not say.
   ```

4. Discuss: would you say this to a colleague? Does anything label their personality?

---

## Step 3.4: Team AI working agreement (8 min)

You use this agreement in Lab 4.

1. In **Word for the web**, create a new blank document named `FreshCart AI Working Agreement`. Click **Copilot** on the **Home** tab.
2. Copy this prompt and press **Enter**.

   ```text
   Write a FreshCart Team AI Working Agreement with 6 short rules for how our Scrum team uses AI tools. Cover: human review of all AI output, no customer or personal data in AI tools, no AI metrics used to judge individuals, AI does not replace our Scrum events or conversations, verify facts and numbers, and say when content is AI-assisted.
   ```

3. Edit the rules until everyone agrees. Add one of your AI principles from Lab 1 if it is missing.

**Expected result:** An AI working agreement everyone agrees to, saved in OneDrive.

---

## Step 3.5: Team share-out (4 min)

The SM shares for the team.

- Which sprint went badly, and why?
- What are your 3 retro actions?
- What is the strongest rule in your AI working agreement?

---

## If you finish early

- Ask Copilot in Excel to add an **At-Risk Items** list from the **Work Items** sheet. The driver app handoff should show as carried over 3 times.
- Try Card 1 again in the **Coach** stance and compare.
