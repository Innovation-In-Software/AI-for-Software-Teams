# Lab 2: Product Owner, The Recipe Feed Decision

| | |
|---|---|
| **Module** | 2. AI for Product Owners / Product Managers |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | **Product Owner.** Pick one person to be PO for this lab. The PO makes the final call on every decision. |
| **Tools** | ChatGPT desktop app, Excel on the web with Copilot, ChatGPT for Excel add-in |

## The situation

Casey Morgan, VP of Marketing, wants a **recipe sharing feed** in Sprint 6:

> "The CEO loves it, our competitor already has one, and I promised a partner we would launch it."

The FreshCart brief tells a different story. Carts are abandoned, deliveries are late, and the app rating is falling.

As the PO team, you will listen to what customers say, build your own backlog from it with AI, and decide what Sprint 6 builds. AI does the heavy lifting. You make every decision.

**What you will build**

- A product vision and a measurable product goal
- Feedback themes, a summary, and a persona, made with your own prompts
- Your own backlog of 8 to 10 user stories, built from customer evidence
- A ranked backlog, a Sprint 6 plan, and a Sprint 6 goal
- A reply to Casey, written from a PO stance and backed by your data
- An import file for your team's tracker, made with AI and checked by you
- A quick check of what the AI got wrong

## Objectives

By the end of this lab you will be able to:

- **Summarize** a case study and **draft** a product vision and goal with AI.
- **Write** your own prompts to analyze customer feedback and **build** an evidence-based persona.
- **Create** a backlog of user stories from customer evidence with AI help.
- **Prioritize** a backlog and **plan** a sprint, keeping every decision with the PO.
- **Apply** a Product Owner stance to answer a stakeholder with data.
- **Audit** AI output for made-up numbers, unsupported assumptions, and decisions that belong to the PO.

## Before you start

**Accounts** (your instructor gives you these)

- ChatGPT account
- Microsoft 365 work account (for Excel, OneDrive, and Copilot)

**Files** in `C:\LabFiles\Lab Materials`

- `FreshCart-Brief.md`
- `Customer-Feedback.xlsx` (60 customer reviews and survey answers)

**You write the prompts.** In steps 2.2 to 2.4, each task gives you a goal and what good looks like. Write the prompt in your own words. If you get stuck, open the example prompt under it.

**How this lab flows.** You work in one place at a time.

| Step | Where |
|---|---|
| 2.1 | ChatGPT desktop app |
| 2.2 to 2.6 | One Excel workbook, with Copilot and the ChatGPT add-in |
| 2.7 | Look back at what you made |

---

## Step 2.1: What are we solving?

> Covers: **Case study kickoff** and **AI tools for strategic planning and vision**

1. Open `FreshCart-Brief.md` in VS Code or Notepad. Everyone reads it.
2. The PO opens the **ChatGPT** desktop app and clicks **New chat**.
3. Click the **+** button in the message box and choose to add a file. Select `FreshCart-Brief.md`.
4. Copy this prompt and press **Enter**.

   ```text
   I am the Product Owner of FreshCart. The attached brief is our case study.

   1. In 5 bullets, summarize the biggest problems FreshCart has. Use the numbers in the brief.
   2. Draft 3 options for a product vision. One sentence each, under 25 words, focused on the customer.
   3. Draft one product goal for next quarter. Make it measurable, and use only the targets in the brief.

   Use only facts from the brief. Label anything you assume as an assumption.
   ```

5. ChatGPT drafted 3 vision options. The PO picks the best one, or combines parts of them into one sentence.
6. Read the product goal. The PO edits it until they would put their name on it. Ask ChatGPT for changes in your own words, or rewrite it yourself.

**Expected result:** A summary of FreshCart's biggest problems, a vision the PO chose, and a product goal the PO owns. It uses the brief's targets: cart abandonment under 45% and on-time deliveries at 90%.

---

## Step 2.2: What do customers say?

> Covers: **AI tools for understanding the audience**

1. Open Edge or Chrome and go to **office.com**. Sign in with your Microsoft 365 work account.
2. Click **OneDrive** in the left app bar (or **My Content**).
3. Click **Upload > Files**. Select `C:\LabFiles\Lab Materials\Customer-Feedback.xlsx`.
4. Click the uploaded file to open it in **Excel for the web**. You see 60 rows on the **Feedback** sheet. You use this one workbook for steps 2.2 to 2.6.
5. On the **Home** tab, click **Copilot**. If you see a mode menu, choose **Allow editing**.

**Task 1: Find the themes**

6. Write a prompt for Copilot that:
   - tags every row with a **Theme** and a **Sentiment** (Positive, Neutral, or Negative)
   - adds a **Summary** sheet with the number of rows for each theme, biggest first, and a chart

   **Good looks like:** short, clear theme names. One theme per row. The Summary counts add up to 60.

   <details>
   <summary>Example prompt</summary>

   ```text
   On the Feedback sheet, add two columns. Theme: one short theme for each row, for example Delivery fees, Late delivery, Substitutions, Checkout crash, Promo codes, Search and speed, Positive experience. Sentiment: Positive, Neutral, or Negative, based on the text and the rating. Then add a new sheet named Summary with a table of row counts by Theme, sorted biggest first, and a bar chart of the counts.
   ```

   </details>

7. Check Copilot's work. Pick 5 random rows and read the text. Do you agree with the theme and sentiment? Fix any you disagree with. Do the counts add up to 60?

**Task 2: Meet your customer**

8. Write a second prompt that adds a **Persona** sheet with a persona for your most common unhappy shopper and an empathy map (Says, Thinks, Does, Feels).

   **Good looks like:** every point cites the feedback IDs behind it, like (FB-012). Anything with no source is labeled ASSUMPTION. No made-up statistics.

   <details>
   <summary>Example prompt</summary>

   ```text
   Using the Feedback sheet, add a new sheet named Persona with one persona for our most common unhappy shopper (name, one-line description, goals, frustrations) and an empathy map with four boxes: Says, Thinks, Does, Feels. After every point, cite the feedback IDs that support it, like (FB-012). Label any point with no supporting row as ASSUMPTION. Do not invent statistics.
   ```

   </details>

**Expected result:** Your Summary sheet shows what customers complain about most. Late deliveries, delivery fees, and checkout crashes are usually at the top. No customer asks for recipes. Your persona is backed by real feedback IDs.

---

## Step 2.3: Build your backlog

> Covers: **AI tools for planning, tracking, and execution**

Now turn what customers said into work the team can build.

1. On the **Home** tab, click **Add-ins**. Search for **ChatGPT**. If it is not already added, click **Add**.
2. Open **ChatGPT** from the ribbon or the add-ins list. Sign in with your ChatGPT account when asked.

**Task 3: Draft the stories**

3. In the ChatGPT side panel, write a prompt that turns your biggest themes into **8 to 10 user stories** on a new sheet named **Our Backlog**.

   **Good looks like:** each story has:
   - a short **Title**
   - a **Story** that says who the shopper is, what they want, and why
   - 3 **Acceptance Criteria** in Given, When, Then format
   - the **Evidence**: feedback IDs that show customers need it
   - no Story Points yet. The team adds those.

   <details>
   <summary>Example prompt</summary>

   ```text
   Using the Summary and Feedback sheets, create a new sheet named Our Backlog with 8 to 10 user stories that fix the biggest customer problems. Columns: Title, Story (who the shopper is, what they want, and why), Acceptance Criteria (3 criteria in Given, When, Then format), Evidence (the feedback IDs that support it). Do not add story points.
   ```

   </details>

**Task 4: Make it yours**

4. Read every story as a team. Merge stories that ask for the same thing. Cut weak ones. Fix any acceptance criteria the PO would not sign. Ask the add-in for changes in your own words, for example `Merge the two ETA stories into one`.
5. Add a **Story Points** column. As a team, estimate each story with 1, 2, 3, 5, 8, or 13. Sizing is a team decision, so do not ask AI to do it.
6. Add Casey's request as a new row. Title: `Recipe sharing feed`. Evidence: `None. Requested by the VP of Marketing`. Story Points: `13`.

**Expected result:** An **Our Backlog** sheet with 8 to 11 stories that your team wrote with AI, sized by your team, and linked to real customer feedback. The recipe feed is on the list, with no evidence behind it.

---

## Step 2.4: What goes in Sprint 6?

> Covers: **AI tools for planning, tracking, and execution**

**Task 5: Rank the backlog**

1. Write a prompt for Copilot or the ChatGPT add-in that suggests an order for **Our Backlog**.

   **Good looks like:** the order uses your evidence and the brief's priorities (cart abandonment first, late deliveries second). Each rank has a one-sentence reason. The AI does not change your Story Points.

   <details>
   <summary>Example prompt</summary>

   ```text
   On the Our Backlog sheet, add a Suggested Rank column and a Reason column. Rank 1 is the story that best fixes the biggest customer problems, with cart abandonment first and late deliveries second. Use the Summary sheet counts and the Evidence column. Give a one-sentence reason for each rank. Do not change the Story Points.
   ```

   </details>

2. The **PO** decides the final order. Change any rank the PO disagrees with.
3. The PO makes the call: **is the recipe feed in Sprint 6, yes or no?**
4. Plan Sprint 6. Start at the top of your list and add stories until you reach about **24 points**. That is how much the team finishes in a sprint.

**Task 6: Set the Sprint 6 goal**

5. Ask the AI for 3 options for a Sprint 6 goal, based on the stories in your Sprint 6 plan. Each should be one sentence.
6. The PO picks one or rewrites it, and types it above the backlog or on a new sheet.

**Expected result:** A ranked backlog, a Sprint 6 plan of about 24 points, a Sprint 6 goal the PO chose, and a clear yes or no on the recipe feed.

---

## Step 2.5: Tell Casey

> Covers: **Product Owner accountabilities and stances**

A PO can answer a stakeholder in different ways, called stances.

1. Read the stances. As a team, pick the **one** you want to use with Casey.

   | Stance | What it sounds like |
   |---|---|
   | Visionary | Connects the request to the product vision and goal |
   | Customer representative | Brings in what customers actually say |
   | Decision maker | Owns the backlog order and makes a clear call |
   | Experimenter | Proposes a small, cheap test to learn first |
   | Collaborator | Invites the stakeholder to work on the problem together |
   | Influencer | Persuades with data and shared interests, not authority |

2. In the ChatGPT side panel, copy this prompt. Fill in the 2 blanks in brackets. Press **Enter**.

   ```text
   Casey Morgan, VP of Marketing, wants a recipe sharing feed in Sprint 6. Casey says the CEO loves it, a competitor has one, and Marketing promised a partner it would launch.

   Our decision: the recipe feed [is / is not] in Sprint 6. Write my reply to Casey as the Product Owner, using the [stance] stance. Use real numbers from the Summary and Our Backlog sheets in this workbook. Explain what Sprint 6 will do. Keep it under 120 words. Keep the Product Owner in charge of the backlog.
   ```

3. Read the reply. Does it use real numbers from your sheets? Does it promise anything the PO should not, like a date?
4. Try one more stance. Type `Rewrite the reply using the Experimenter stance` (or any other stance). Which reply would work better on Casey, and why?

**Expected result:** A short, respectful reply to Casey that explains your decision with your own customer evidence and keeps the PO in charge.

---

## Step 2.6: Get it into your tracker

> Covers: **AI tools for planning, tracking, and execution**

Most teams track work in a tool like Jira, Azure DevOps, or Monday.com. Retyping every story into it is toil, so let AI do the copying.

**Task 7: Track it**

1. On the **Our Backlog** sheet, add a **Status** column. The PO sets **Sprint 6** for the stories in your Sprint 6 plan and **Backlog** for the rest.
2. Add a **Notes** column. In the recipe feed row, the PO writes one sentence that explains the decision, for example `Not in Sprint 6. No customer feedback asks for it. Revisit after a small test.`

**Task 8: Make an import file**

3. Pick the tracker your company uses. If you are not sure, pick Jira.
4. Write a prompt for Copilot or the ChatGPT add-in that copies **Our Backlog** to a new sheet named **Tracker Import**, laid out the way your tracker expects a CSV import file.

   **Good looks like:** one row per story. The story and its acceptance criteria are in the description. Story Points and Status are kept. The column names match your tracker. No words, criteria, or numbers are changed.

   <details>
   <summary>Example prompt</summary>

   ```text
   Create a new sheet named Tracker Import from the Our Backlog sheet, ready to import into Jira as a CSV file. One row per story. Columns: Summary (the Title), Issue Type (Story), Description (the Story, then the Acceptance Criteria), Story Points, Sprint (Sprint 6 or blank), Labels (the main theme). Do not change any text or numbers.
   ```

   </details>

5. Check the AI's copy. Pick 2 stories and compare them with **Our Backlog** word for word. Did any criteria, points, or numbers change?
6. Click the **Tracker Import** sheet. Click **File > Export > Download as CSV**. This is the file you would import into your tracker. You do not import it in this lab.

**Expected result:** Our Backlog shows which stories are in Sprint 6 and why the recipe feed waits. A Tracker Import sheet and a downloaded CSV are ready for your team's tracker, checked by a person.

> **Why this matters:** AI is great at reformatting, but a criterion lost in the copy becomes a requirement nobody tests. In Lab 4 you see what happens when acceptance criteria and code do not match.

---

## Step 2.7: Check the AI

> Covers: **Cautions for Product Owners**

Look back at your ChatGPT chat and your workbook. As a team, answer these questions out loud. Fix anything you find where it is.

1. **Did AI use a number that is not in the brief or the feedback?** Check the reply to Casey, the Reason column, and the persona.
2. **Is the evidence real?** Pick one story. Open 2 of its feedback IDs on the Feedback sheet. Do they really support the story?
3. **Did the persona assume something with no feedback ID?** For example an age, a job, or an income.
4. **Did AI make a call that belongs to the PO?** For example the order, the Sprint 6 plan, or the answer to Casey.

**Expected result:** The team found at least one problem and fixed it. The PO can say which decisions they made, not the AI.

> **Why this matters:** AI writes with confidence even when it is guessing. A made-up number in a reply to a VP is hard to take back.

---

## Step 2.8: Team share-out

The PO shares for the team.

- What is your product vision and product goal?
- What are your top 3 stories, and which customer feedback led to them?
- What is your Sprint 6 goal, and where did the recipe feed land?
- Which stance did you use with Casey?
- What did your AI check catch?

---

## If you finish early: Build a user-story skill

In step 2.3 your team agreed on what a good story looks like. A skill can package that standard so every story comes out the same way, the same idea as your `status-report` skill from Lab 1.

One person does this on their own machine and shares their screen.

1. Copy `C:\LabFiles\Lab Materials\Customer-Feedback.xlsx` into your `Documents\lab1` folder.
2. Open the **ChatGPT** desktop app, choose **Codex**, and open your `lab1` project. Start a new thread.
3. Copy this prompt and press **Enter**. Approve each file Codex wants to create.

   ```text
   $skill-creator Create a skill named user-story in this project at .agents/skills/user-story.

   The skill turns one customer feedback theme into user stories for the FreshCart team. It reads the Feedback sheet in Customer-Feedback.xlsx.

   Every story must have:
   - a short Title
   - a Story that says who the shopper is, what they want, and why
   - 3 Acceptance Criteria in Given, When, Then format
   - Evidence: the feedback IDs that support it
   - no story points, because the team sizes stories

   Show the stories in the chat as a table. Do not change Customer-Feedback.xlsx.
   ```

4. Start a new thread. Copy this prompt and press **Enter**. If Codex asks to run a command to read the Excel file, approve it.

   ```text
   $user-story Write stories for the Late delivery theme.
   ```

5. Compare the skill's stories with the ones your team wrote in Excel. Did the skill follow your standard? What did your team fix by hand that the skill does not know yet? Add one of those fixes to the skill's `SKILL.md`.

**Expected result:** A `user-story` skill in `lab1\.agents\skills\user-story`, and a set of stories that meet your team's standard. Your team's standard now lives in a file, not just in people's heads.

---

## Completion checklist

- [ ] Problem summary, a chosen vision, and a product goal the PO owns
- [ ] Feedback sheet with Theme and Sentiment, plus Summary and Persona sheets
- [ ] Our Backlog sheet with 8 to 10 stories, each with evidence
- [ ] Stories merged, cut, and sized by the team
- [ ] Backlog ranked, Sprint 6 planned to about 24 points, and a Sprint 6 goal chosen
- [ ] Recipe feed decision made by the PO
- [ ] Reply to Casey written from a stance, and a second stance compared
- [ ] Status and Notes added, with the recipe feed decision recorded
- [ ] Tracker Import sheet checked and downloaded as CSV
- [ ] AI check done and at least one fix made

## Troubleshooting

| Problem | Try this |
|---|---|
| Copilot or the add-in did not do what I asked | Be specific. Name the sheet, the columns, and what each column should hold. If you are still stuck, open the example prompt. |
| I do not see **Copilot** on the Home tab | Look for the Copilot icon at the right end of the ribbon or the lower right of the sheet. Make sure the file is saved in OneDrive (a file opened from Downloads may be read-only). Refresh the page. Ask your instructor to check your Copilot license. |
| Copilot only answers in chat and does not change the file | Open the mode menu in the Copilot pane and choose **Allow editing**. If there is no such option, your account has chat only. Ask Copilot for the result, then copy it into the sheet yourself. |
| The **ChatGPT** add-in is not in **Home > Add-ins** | Click **Add-ins > More Add-ins**, search for **ChatGPT**, and click **Add**. If your organization blocks add-ins, ask your instructor. As a fallback, use the ChatGPT desktop app and paste the Summary table into your prompt. |
| The ChatGPT add-in will not sign in | Allow pop-ups for office.com. Sign in with your ChatGPT account, not your Microsoft account. |
| The reply to Casey has no real numbers | Select the table on the **Summary** sheet first, then run the prompt again. |
| I cannot find **Download as CSV** | Click **File > Export**. If it is not there, click **File > Save As > Download a Copy**. The .xlsx file can be imported by most trackers too. |
| `$user-story` is not found (extension) | Make sure Codex is open on your `lab1` project. Type `/` and look for the skill in the list. |
| A button or menu has moved | Microsoft 365 changes often. Look for the same word in the nearest menu. In Excel, use the **Search** box at the top. |
