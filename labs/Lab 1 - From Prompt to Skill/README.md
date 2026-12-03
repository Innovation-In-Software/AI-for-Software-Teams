# Lab 1: From Prompt to Skill

| | |
|---|---|
| **Module** | 1. What Is AI? |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | Anyone. The **driver** changes at every step. |
| **Tools** | ChatGPT desktop app. Steps 1.3 to 1.5 use **Codex** inside the ChatGPT desktop app. Microsoft Copilot Chat in the browser for step 1.2. |

**What you will build**

- An `AGENTS.md` file with standing instructions for status reports
- A working `status-report` skill that turns raw notes into a Word report and an Excel metrics workbook (you reuse it in Lab 3)
- Two runs of the same prompt that show how AI output changes from run to run

## Objectives

By the end of this lab you will be able to:

- **Classify** product features as rule-based, predictive ML, generative, or agentic AI.
- **Compare** answers from two popular AI tools.
- **Explain** why the same prompt gives different output each time.
- **Create** standing instructions in `AGENTS.md` and a reusable skill with the built-in skill creator.
- **Use** the `/compact` command and check what the AI still remembers.

## Before you start

**Accounts** (your instructor gives you these)

- ChatGPT account
- Microsoft 365 work account

**Files** in `C:\LabFiles\Lab Materials`

- `Feature-Cards.md`
- `Status-Notes.md`
- `Status-Notes-Week2.md`
- `Report-Template.md`
- `FreshCart-Brief.md` (read the first page now)

**How the team works in this lab**

- Pick a new driver for each step.
- The driver shares their screen or turns their monitor so everyone can see.
- In steps 1.3 to 1.5, **everyone** also does the steps on their own machine. This way every person has the `status-report` skill for Lab 3.

---

## Part A: What is AI?

### Step 1.1: Sort the feature cards

> Covers: **AI introduction and types** and **Generative and Predictive AI**

1. Open File Explorer and go to `C:\LabFiles\Lab Materials`.
2. Open `Feature-Cards.md` in VS Code or Notepad.
3. As a team, briefly discuss which group each card belongs in: **rule-based**, **predictive ML**, **generative**, or **agentic**. No need to write anything down.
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
8. Compare ChatGPT's answers with what your team said. Briefly discuss any card where you disagree. Who is right? Can both be right?

**Expected result:** ChatGPT's sort, and at least 1 card your team disagreed on. Most teams disagree on Card 2 (chatbot) or Card 3 (substitutions).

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
5. Paste the same prompt into Microsoft Copilot Chat and press **Enter**.
6. Put the two answers side by side. Briefly discuss these questions as a team.

   - Did each tool say which parts are guesses?
   - Did either add numbers we never gave it?
   - Which answer would you show the VP?

7. Other popular tools include Google Gemini, Claude, and GitHub Copilot. Ask: which ones has anyone on the team used?

**Expected result:** Your team can name one strength of each tool. You may notice that one or both tools added numbers that were not in the prompt.

---

## Part B: Standing instructions

### Step 1.3: Standing instructions with AGENTS.md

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
9. Copy this starter into `AGENTS.md` and save with **Ctrl+S**. Read the rules together.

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
14. Briefly discuss: what is the same, and what changed between the two runs?

**Expected result:** You have `AGENTS.md`, `report-agents-run1.md`, and `report-agents-run2.md`. You did not repeat the rules in your prompt, yet both reports follow them. The two reports are similar but **not word-for-word the same**.

> **Why this matters:** Large language models pick each next word using probability. The same prompt can give different output every time. This is called **drift**. Clear instructions reduce drift. They do not remove it.

---

## Part C: Skills

### Step 1.4: List skills and build a status-report skill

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

**Expected result:** Your `lab1` folder has `.agents\skills\status-report\SKILL.md` and `.agents\skills\status-report\assets\report-template.md`. After `/compact`, Codex still lists the main report rules (template, no invented numbers, Not reported, flag claims) and the skill location. It may forget small details. Briefly discuss which ones.

> **Why this matters:** A prompt helps once. `AGENTS.md` helps every time in this folder. A skill packages the steps, rules, and template so anyone on the team gets the same process with one command.

### Step 1.5: Run the skill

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

4. Go to **onedrive.com** and sign in with your Microsoft 365 work account. Click **Upload > Files**, go to `Documents\lab1`, and upload the 2 new `.docx` files and the 2 new `.xlsx` files.
5. Open both Word reports and both Excel workbooks. Check that the numbers match.
6. Briefly discuss as a team: what did the skill standardize, and what still needs a human?

**Expected result:** Two skill reports with the same structure, each as a Word document and an Excel workbook. Both say **Not reported** for missing numbers (app rating in week 1, on-time deliveries in week 2). Week 2 flags "customers love the new reorder button" as unverified. A human still needs to check facts, choose what the VP must decide, and spot conflicts in the notes.

---

## Completion checklist

- [ ] Feature cards sorted by ChatGPT and discussed
- [ ] ChatGPT and Copilot Chat answers compared
- [ ] `AGENTS.md` saved in `Documents\lab1`, with 2 report runs compared
- [ ] `status-report` skill saved in `Documents\lab1\.agents\skills\status-report`
- [ ] `/compact` run and memory checked
- [ ] Skill run on both notes files, with a Word report and an Excel workbook for each

**You are done with Lab 1.**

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
| ChatGPT remembers things from other chats | Your account may have memory turned on. Use **Temporary Chat** from the top of a new chat. |
| A button or menu has moved | These apps change often. Look for the same word in the nearest menu, or use the app's search. Tell your instructor so they can update the lab. |
