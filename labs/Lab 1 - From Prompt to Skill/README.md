# Lab 1: From Prompt to Skill

| | |
|---|---|
| **Module** | 1. What Is AI? |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | Anyone. The **driver** changes at every step. |
| **Tools** | ChatGPT desktop app. Steps 1.4 to 1.6 use **Codex** inside the ChatGPT desktop app. Microsoft Copilot Chat in the browser for step 1.2. |

**What you will build**

- An `AGENTS.md` file with standing instructions for status reports
- A working `status-report` skill that turns raw notes into a Word report and an Excel metrics workbook (you reuse it in Lab 3)
- A drift comparison that shows how AI output changes from run to run
- 3 team AI principles

## Objectives

By the end of this lab you will be able to:

- **Classify** product features as rule-based, predictive ML, generative, or agentic AI.
- **Compare** answers from two popular AI tools.
- **Write** a structured prompt with role, context, task, format, and constraints.
- **Explain** why the same prompt gives different output each time.
- **Create** standing instructions in `AGENTS.md` and a reusable skill with the built-in skill creator.
- **Use** the `/compact` command and check what the AI still remembers.
- **Evaluate** how AI helps and hurts each Agile Manifesto value.

## Before you start

**Accounts** (your instructor gives you these)

- ChatGPT account (use other way to login and enter provided API key; skip setup)
- Microsoft 365 work account

**Files** in `C:\LabFiles\Lab Materials`

- `Feature-Cards.md`
- `Status-Notes.md`
- `Status-Notes-Week2.md`
- `Report-Template.md`
- `FreshCart-Brief.md` (read the first page now)

**How the team works in this lab**

- Pick a driver for each step. Write the order here: 1.1 ______ 1.2 ______ 1.3 ______ 1.4 ______ 1.5 ______ 1.6 ______ 1.7 ______
- The driver shares their screen or turns their monitor so everyone can see.
- In steps 1.4 to 1.6, **everyone** also does the steps on their own machine. This way every person has the `status-report` skill for Lab 3.

---

## Part A: What is AI?

### Step 1.1: Sort the feature cards

> Covers: **AI introduction and types** and **Generative and Predictive AI**

1. Open File Explorer and go to `C:\LabFiles\Lab Materials`.
2. Open `Feature-Cards.md` in VS Code or Notepad.
3. As a team, sort the 8 cards into **rule-based**, **predictive ML**, **generative**, or **agentic**. Write your answer and one reason on each card.
4. Open the **ChatGPT** desktop app from the Start menu. Sign in if asked.
5. In the left sidebar, click **New chat**.
6. Copy this prompt into the message box. Do not send it yet.

   ```text
   I am on a software team learning about types of AI. Sort each of these 8 FreshCart app features into exactly one group: rule-based, predictive ML, generative, or agentic.

   For each card give:
   - the group
   - a one-sentence reason
   - your confidence (high, medium, or low)

   Then list any cards that could fit more than one group and explain why.

   Cards:
   ```

7. Copy all 8 cards from `Feature-Cards.md` and paste them under the word `Cards:`. Press **Enter**.
8. Compare ChatGPT's answers with your team's answers. Circle every card where you disagree.
9. Discuss each disagreement. Who is right? Can both be right?

**Expected result:** Your team has a sorted list of 8 cards, ChatGPT's sort, and at least 1 card you disagreed on. Most teams disagree on Card 2 (chatbot) or Card 3 (substitutions).

> **Why this matters:** The type of AI changes how you test it. A rule can be checked with one test. A prediction is right only most of the time. Generated text can sound sure and still be wrong.

### Step 1.2: Compare two popular AI tools

> Covers: **Popular AI tools**

1. In the ChatGPT desktop app, click **New chat**.
2. Copy this prompt and press **Enter**.

   ```text
   FreshCart is a grocery delivery app. 60% of shopping carts are abandoned before payment. List the 5 most likely causes and one quick, low-cost experiment to test each cause. Keep it under 200 words. Say which parts are guesses.
   ```

3. Open Edge or Chrome. Go to **copilot.cloud.microsoft** (or **m365.cloud.microsoft/chat**).
4. Sign in with your **Microsoft 365 work account**. Check that you see the **Work** label or the green shield. This means your chat is protected by your organization.

> If m365.cloud.microsoft/chat is unavailable, simply use copilot in Excel with Chat mode

5. Paste the same prompt into Microsoft Copilot Chat and press **Enter**.
6. Put the two answers side by side. Fill in this table together.

   | Question | ChatGPT | Copilot Chat |
   |---|---|---|
   | Did it say which parts are guesses? | | |
   | Did it add any numbers we never gave it? | | |
   | Which answer would you show the VP? | | |

7. Other popular tools include Google Gemini, Claude, and GitHub Copilot. Ask: which ones has anyone on the team used?

**Expected result:** A filled-in comparison table. Your team can name one strength of each tool. You may notice that one or both tools added numbers that were not in the prompt.

---

## Part B: Prompting

### Step 1.3: Vague prompt vs structured prompt

> Covers: **Prompt engineering**

1. Open `Status-Notes.md` in Notepad. Press **Ctrl+A**, then **Ctrl+C** to copy all of it.
2. In ChatGPT, click **New chat**. Type this vague prompt, then paste the notes under it, and press **Enter**.

   ```text
   Write a status report from these notes.
   ```

3. Read the result. Note anything you would not send to a VP.
4. Open `Report-Template.md` and copy all of it.
5. Click **New chat**. Copy the structured prompt below. Paste the template and the notes where shown. Press **Enter**.

   ```text
   ROLE: You are the Scrum Master of the FreshCart product team.

   CONTEXT: FreshCart is a grocery delivery app. Our sponsor is Jordan Avery, VP of Digital, who is busy and not technical. Below are this week's raw team notes and our report template.

   TASK: Write this week's status report for Jordan.

   FORMAT: Use the template exactly, with all 7 sections in the same order. Use short bullets. Use a table for metrics.

   CONSTRAINTS:
   - Use only facts and numbers that appear in the notes.
   - If a number is missing, write Not reported.
   - Under 350 words.

   TEMPLATE:
   [paste Report-Template.md here]

   NOTES:
   [paste Status-Notes.md here]
   ```

6. Run the structured prompt **1 more time**. Click **New chat** first and paste the exact same prompt. You now have 2 runs.
7. Line up the 2 runs side by side. Fill in this drift table.

   | Check | Run 1 | Run 2 |
   |---|---|---|
   | App rating shown as | | |
   | Number of risks listed | | |
   | Decisions for Jordan listed | | |
   | Any number not in the notes? | | |

**Expected result:** The structured prompt is much better than the vague prompt. The 2 structured runs are similar but **not identical**. Wording, risk order, and what counts as a "decision" change between runs.

> **Why this matters:** Large language models pick each next word using probability. The same prompt can give different output every time. This is called **drift**. Good prompts reduce drift. They do not remove it.

### Step 1.4: Standing instructions with AGENTS.md

> Covers: **Proven practices**

Everyone does this step on their own machine. The driver goes first and shows the team.

1. Open File Explorer. Go to your **Documents** folder.
2. Right-click an empty area and choose **New > Folder**. Name it `lab1`.
3. Copy these 3 files from `C:\LabFiles\Lab Materials` into `lab1`: `Status-Notes.md`, `Status-Notes-Week2.md`, `Report-Template.md`.
4. In the ChatGPT desktop app, open the product selector and choose **Codex**.
5. Click **Add new project** (or press **Ctrl+O**). Select your `Documents\lab1` folder.
6. Check the permission control below the message box. Choose **Ask for approval**. Codex will now ask before it changes any file.
7. Open VS Code. Click **File > Open Folder** and open `Documents\lab1`.
8. Click **File > New File**. Name it `AGENTS.md` and save it in the `lab1` folder.
9. Copy this starter into `AGENTS.md`. Change at least one rule as a team. Save with **Ctrl+S**.

   ```markdown
   # FreshCart team instructions

   ## Audience
   - Status reports are for Jordan Avery, VP of Digital.
   - Jordan is busy and not technical. Use plain language.

   ## Required sections
   - Follow Report-Template.md exactly, with all 7 sections in order.
   - Keep reports under 350 words.

   ## Data rules
   - Never invent, estimate, or round numbers. Use only numbers from the notes.
   - If a number is missing, write Not reported and list it under Data gaps.
   - Flag any claim that has no data behind it, for example "customers love it".
   - Use roles, not personal names, as owners of risks.

   ## Files
   - Save every report as a new file in this folder.
   ```

10. Back in Codex, start a new thread. Copy this prompt and press **Enter**.

    ```text
    Write this week's status report from Status-Notes.md. Save it as report-agents-run1.md.
    ```

11. When Codex asks for approval to create the file, read the request and click to approve.
12. Start another new thread. Run the same prompt again, but save as `report-agents-run2.md`.
13. Open both files in VS Code. Click the first file, then **Ctrl+click** the second, right-click, and choose **Compare Selected**.

**Expected result:** You have `AGENTS.md`, `report-agents-run1.md`, and `report-agents-run2.md`. You did not repeat the rules in your prompt, yet both reports follow them. The two reports are **more consistent** than the 1.3 runs, but still not word-for-word the same.

---

## Part C: Skills

### Step 1.5: List skills and build a status-report skill

> Covers: **Built-in skills and commands, run by students**

Everyone does this step on their own machine.

1. In Codex, start a new thread in your `lab1` project.
2. Type `/` in the message box. Scroll the list. Find the **skills** that are available (for example `skill-creator`). Press **Esc** to close the list.
3. Ask Codex to list them for you. Copy this prompt and press **Enter**.

   ```text
   List the skills available to you right now. For each one, give its name, a one-line description, and whether it is built in or comes from this project.
   ```

4. Now use the built-in skill creator. Type `$skill-creator` (or pick **skill-creator** from the `/` list). Then add this text and press **Enter**.

   ```text
   $skill-creator Create a skill named status-report in this project at .agents/skills/status-report.

   The skill turns raw FreshCart team notes into the weekly status report for Jordan Avery, VP of Digital.

   Include:
   - SKILL.md with a clear name and description so you know when to use it
   - Step-by-step instructions that follow the rules in AGENTS.md
   - A copy of Report-Template.md saved inside the skill as assets/report-template.md
   - Instructions to save the report as a Word document named status-report-[week].docx in the current folder
   - Instructions to save the Key metrics and Risks and blockers tables as an Excel workbook named status-report-[week].xlsx, one sheet for each table

   Do not change AGENTS.md or the notes files.
   ```

5. Answer any questions the skill creator asks. Approve each file it wants to create.
6. In VS Code, look in the Explorer panel. Open `.agents > skills > status-report > SKILL.md`. Check that it has:
   - a `name:` and `description:` at the top
   - steps that match your AGENTS.md rules
   - a link to `assets/report-template.md`
   - steps that save a `.docx` file and an `.xlsx` file
7. This conversation is now long. Type this command and press **Enter**.

   ```text
   /compact
   ```

8. Codex summarizes the conversation to free up space. Now test what it remembers. Copy this prompt and press **Enter**.

   ```text
   Without opening any files, tell me the rules every FreshCart status report must follow and where the status-report skill is saved.
   ```

**Expected result:** Your `lab1` folder has `.agents\skills\status-report\SKILL.md` and `.agents\skills\status-report\assets\report-template.md`. After `/compact`, Codex still lists the main report rules (template, no invented numbers, Not reported, flag claims) and the skill location. It may forget small details. Note which ones.

> **Why this matters:** A prompt helps once. `AGENTS.md` helps every time in this folder. A skill packages the steps, rules, and template so anyone on the team gets the same process with one command.

### Step 1.6: Run the skill

> Covers: **Built-in skills and commands, run by students**

1. In Codex, start a **new thread**. This proves the skill works without the earlier chat.
2. Copy this prompt and press **Enter**. Codex may ask to run commands to build the Word and Excel files. Approve each request.

   ```text
   $status-report Use Status-Notes.md. This is Sprint 5, week 1.
   ```

3. Start another new thread. Copy this prompt and press **Enter**.

   ```text
   $status-report Use Status-Notes-Week2.md. This is Sprint 5, week 2. Also read Status-Notes.md for last week's numbers.
   ```

4. Go to **office.com** and open **OneDrive**. Click **Upload > Files**, go to `Documents\lab1`, and upload the 2 new `.docx` files and the 2 new `.xlsx` files.
5. Open both Word reports. Compare them with each other and with your 1.3 runs and AGENTS.md runs. Open both Excel workbooks. Check that the numbers match the Word reports.
6. Fill in this table as a team.

   | Standardized by the skill | Still needs a human |
   |---|---|
   | | |
   | | |
   | | |

**Expected result:** Two skill reports with the same structure, each as a Word document and an Excel workbook. Both say **Not reported** for missing numbers (app rating in week 1, on-time deliveries in week 2). Week 2 flags "customers love the new reorder button" as unverified. A human still needs to check facts, choose what the VP must decide, and spot conflicts in the notes.

---

## Part D: AI and the Agile Manifesto

### Step 1.7: How AI helps and hurts each value

> Covers: **Agile Manifesto implications**

1. As a team, fill in this table. Write one short idea per cell.

   | Agile value | One way AI helps | One way AI hurts |
   |---|---|---|
   | Individuals and interactions over processes and tools | | |
   | Working software over comprehensive documentation | | |
   | Customer collaboration over contract negotiation | | |
   | Responding to change over following a plan | | |

2. In ChatGPT, click **New chat**. Copy this prompt. Paste your table where shown. Press **Enter**.

   ```text
   Act as a skeptical Agile coach. Below is my team's view of how AI helps and hurts each Agile Manifesto value. For each row, challenge our answer with one tough question and point out anything we missed. Be direct and brief.

   [paste your table here]
   ```

3. Discuss the challenges. Change your table if you agree.
4. Agree on **3 team AI principles**. Each one should be one sentence your team will actually follow. Example: "A person reviews every AI output before it leaves the team."
5. Write them here:
   1. ____________________
   2. ____________________
   3. ____________________

**Expected result:** A completed table and 3 team AI principles everyone agrees with.

---

## Step 1.8: Team share-out

Pick one person to share.

- Which feature card caused the biggest debate, and why?
- Show your drift table. What changed between runs?
- What did the skill standardize, and what still needs a human?
- Read your 3 AI principles.

---

## Completion checklist

- [ ] Feature cards sorted by the team and by ChatGPT
- [ ] ChatGPT vs Copilot Chat comparison table filled in
- [ ] Drift table for 2 structured prompt runs
- [ ] `AGENTS.md` saved in `Documents\lab1`
- [ ] `status-report` skill saved in `Documents\lab1\.agents\skills\status-report`
- [ ] `/compact` run and memory checked
- [ ] Skill run on both notes files, with a Word report and an Excel workbook for each
- [ ] "Standardized vs needs a human" table filled in
- [ ] 3 team AI principles written down

## Troubleshooting

| Problem | Try this |
|---|---|
| I cannot find **Codex** in the ChatGPT desktop app | Look for the product selector at the top of the window or in the left sidebar. Update the app from the Microsoft Store (**Library > Get updates**), then restart it. Ask your instructor if it is still missing. |
| Codex asks me to sign in | Sign in with your ChatGPT account. Use the same account as the ChatGPT chat. |
| Codex cannot see my files | Check the project folder. Click the project name and choose **Edit project**. The folder should be `Documents\lab1`. |
| The `.agents` folder is not in File Explorer | Open VS Code instead. It always shows folders that start with a dot. In File Explorer, click **View > Show > Hidden items**. |
| `$` does not show a list of skills | Type `/` instead and pick the skill from the list. Or type: `Use the status-report skill on Status-Notes.md`. If a new skill does not appear, close and reopen the ChatGPT app. |
| Codex says `python-docx` or `openpyxl` is missing | Approve Codex's request to install it, or open a terminal and run `python -m pip install python-docx openpyxl`. Run the skill again. Tell your instructor so the image can be fixed. |
| Codex made a `.md` file instead of Word and Excel | Ask Codex: `Save that report as a Word document and its tables as an Excel workbook, as the status-report skill says.` Then check that SKILL.md names the `.docx` and `.xlsx` files. |
| Codex did not follow AGENTS.md | Check the file name is exactly `AGENTS.md` and it is in the top of the `lab1` folder. Start a new thread. |
| `/compact` does nothing | Make sure the slash command is the only text in the message box. If the conversation is short, there may be little to compact. |
| Copilot Chat shows no **Work** label | You are signed in with a personal account. Click your profile picture, sign out, and sign in with your Microsoft 365 work account. |
| ChatGPT remembers things from other chats | Your account may have memory turned on. Use **Temporary Chat** from the top of a new chat for the drift test. |
| A button or menu has moved | These apps change often. Look for the same word in the nearest menu, or use the app's search. Tell your instructor so they can update the lab. |
