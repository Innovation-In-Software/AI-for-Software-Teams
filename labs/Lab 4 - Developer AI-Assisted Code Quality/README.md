# Lab 4: Developer, AI-Assisted Code Quality

| | |
|---|---|
| **Module** | 4. AI for Developers |
| **Team** | 3 to 4 people. You are the FreshCart product team. |
| **Lead role** | **Developer.** Pick a new person to be the developer. The developer drives VS Code. The PO and SM pair with the developer and use Codex explanations to follow along. |
| **Tools** | VS Code with the Codex extension and the Python extension, Git Bash, Python 3.11 and pytest |

**What you will build**

- A Definition of Done with rules for AI-generated code, saved in the repo
- A map of the `freshcart-orders` code and its top 3 risks
- pytest tests, including one written from an acceptance criterion
- Fixes for 2 seeded bugs
- A cleaner `calculate_delivery_fee`, using an approach the developer chose
- A faster pick list, measured before and after
- Docstrings and a README section checked by the PO
- A review of every Codex change, a removed secret, and a verified library

## Objectives

By the end of this lab you will be able to:

- **Define** Done rules for AI-assisted code.
- **Use** Codex to explain an unfamiliar codebase and **identify** risks.
- **Generate** tests with AI and **explain** why tests that match current behavior can miss bugs.
- **Choose** between refactoring approaches and **refactor** with tests as a safety net.
- **Find** and **fix** slow code, and **measure** the difference.
- **Document** code with AI and **verify** the explanation against acceptance criteria.
- **Review** AI changes, **remove** a hardcoded secret, and **verify** a suggested library exists.

## Before you start

**Accounts**

- ChatGPT account (used to sign in to Codex in VS Code)

**On your machine**

- VS Code with the **Codex** extension by OpenAI and the **Python** extension by Microsoft
- Git for Windows (Git Bash)
- Python 3.11 or later with pytest

**Who does what**

| Role | During this lab |
|---|---|
| Developer | Types in VS Code and Git Bash. Writes most prompts. Approves or rejects each Codex change. |
| Product Owner | Reads the acceptance criteria for each story. Checks Codex explanations against them. |
| Scrum Master | Keeps time. Checks each change against the Definition of Done. |

The PO and SM can ask Codex questions on their own machines once the code is cloned there too. Step 4.1 shows how.

**You write most of the prompts.** Most tasks give you a goal and what good looks like. Write the prompt in your own words. If you get stuck, open the example prompt under it. In step 4.3 the prompts are given exactly, because the wording decides what the tests find.

---

## Part A: Get ready

### Step 4.1: Set up and agree on Done

> Covers: **Developer accountabilities**

**Clone the repo**

1. Open **Git Bash** from the Start menu. Type these commands.

   ```bash
   cd ~/Documents
   git clone /c/LabFiles/freshcart-orders
   cd freshcart-orders
   code .
   ```

2. VS Code opens the `freshcart-orders` folder. If VS Code asks **Do you trust the authors of the files in this folder?**, click **Yes, I trust the authors**.

**Open Codex**

3. In the VS Code left bar, click the **Codex** icon. (Or press **Ctrl+Shift+P**, type `Codex: Open Codex Sidebar`, and press **Enter**.)
4. If asked, click **Sign in with ChatGPT** and sign in with your ChatGPT account.
5. Below the message box, set the permission control to **Ask for approval**. Codex will now ask before it changes files or runs commands.

**Task 1: Write the Definition of Done**

6. Write a prompt that has Codex create a `DEFINITION_OF_DONE.md` file in the repo for a Scrum team that uses AI coding tools.

   **Good looks like:** a checklist of 12 items or fewer. It has general items (code reviewed, tests pass, acceptance criteria met) and these 4 AI rules:
   - A human reviews every line of AI-generated code before it is merged.
   - New or changed code has tests, checked against acceptance criteria, not just current behavior.
   - No secrets, keys, or passwords in code.
   - Any new library is checked to be real, maintained, and approved.

   <details>
   <summary>Example prompt</summary>

   ```text
   Create DEFINITION_OF_DONE.md in this repo for our Scrum team, which uses AI coding assistants. Use a checklist of 12 items or fewer. Include general items (code reviewed, tests pass, acceptance criteria met) and these AI rules: a human reviews every line of AI-generated code before it is merged, new or changed code has tests that are checked against acceptance criteria and not just current behavior, no secrets or keys in code, and any new library is checked to be real, maintained, and approved. Do not change any other files.
   ```

   </details>

7. Read it as a team. Remove or change any item you would not really follow. The SM checks that it fits the AI working agreement your team wrote in Lab 3.

**Expected result:** The repo is open in VS Code with Codex signed in. `DEFINITION_OF_DONE.md` is in the repo, has 12 items or fewer, includes the 4 AI rules, and the whole team agrees with it.

### Step 4.2: Explore the code with Codex

> Covers: **AI tools for code analysis**

**Task 2: Get a map of the code**

1. Write a prompt that has Codex explain this codebase to your mixed team of a developer, a PO, and an SM.

   **Good looks like:** a table of what each file does, a step-by-step walk through a checkout, and the top 3 risks with file and line numbers, in plain language. Codex does not change any files.

   <details>
   <summary>Example prompt</summary>

   ```text
   Explain this codebase to a mixed team of a developer, a Product Owner, and a Scrum Master.
   1. What does each file do? Use a table.
   2. Show how a checkout flows through the modules, step by step.
   3. List the top 3 risks you see in the code, with file and line numbers. Explain each risk in plain language.
   Do not change any files.
   ```

   </details>

2. The PO and SM read the explanation. Each asks Codex one follow-up question in their own words, for example how the delivery fee is decided.

**Expected result:** Codex explains the 5 Python files and the checkout flow. Its top 3 risks likely include the hardcoded API key in `config.py`, the deeply nested `calculate_delivery_fee`, the slow loop in `inventory.py`, or the missing tests.

---

## Part B: Test and fix

### Step 4.3: Generate tests, find 2 bugs, fix them

> Covers: **AI tools for testing**

The prompts in this step are given exactly. Copy them as they are.

**Generate tests**

1. Copy this prompt into Codex and press **Enter**.

   ```text
   Write pytest tests for pricing.py and delivery.py. Base the expected values on the docstrings and the business rules in README.md. Put the tests in a new tests folder. Do not change any source code.
   ```

2. Read each file Codex wants to create. Approve it.
3. In VS Code, click **Terminal > New Terminal**. Type this command and press **Enter**.

   ```bash
   python -m pytest -v
   ```

4. Read the results. At least one test about the discount, tax, or total should **fail**.
5. Ask Codex why. Copy this prompt and press **Enter**.

   ```text
   Explain why the failing test fails. Is the test wrong or is the code wrong? Quote the docstring or README rule that decides it. Do not change anything yet.
   ```

6. Write down the bug. This is **Bug A**.

**Test from the acceptance criteria**

7. The tests about free delivery probably **pass**. The PO now checks them against the real requirement.
8. The PO reads aloud the acceptance criteria for the story **Free standard delivery for orders of $50 or more**. They are in the prompt below.
9. Copy this prompt into Codex and press **Enter**.

   ```text
   Here are the acceptance criteria from our Product Owner:
   Given my subtotal is exactly $50.00, when I check out with standard delivery, then the delivery fee is $0.00. Given my subtotal is $49.99, when I check out with standard delivery, then the standard delivery fee applies. Given I choose express delivery, when my subtotal is $50.00 or more, then only the express charge applies.

   Add tests to the tests folder that check each criterion exactly, including the edge case at exactly $50.00. Do not change source code.
   ```

10. Run the tests again.

    ```bash
    python -m pytest -v
    ```

11. A new free-delivery test should **fail**. This is **Bug B**. Ask yourself: why did the first tests pass?

**Fix both bugs**

12. Copy this prompt into Codex and press **Enter**.

    ```text
    Fix Bug A and Bug B in the source code with the smallest change possible. Do not change any tests. Explain each fix in one sentence. Then run python -m pytest -v.
    ```

13. Review each change Codex shows you. Approve it only if you understand it. Approve the test command when asked.

**Expected result:** All tests pass.

- **Bug A:** tax was charged on the full subtotal, before the discount. Now tax is charged on the discounted subtotal. A $40.00 order with FRESH10 has tax $2.88 and a total of $38.88 before delivery.
- **Bug B:** free delivery used "more than $50" instead of "$50 or more". Now a $50.00 order gets free standard delivery.

> **Why this matters:** Bug B passed the first tests because AI wrote them from the code and docstring, which had the same mistake. A test that only confirms what the code already does cannot find a wrong requirement. Tests written from acceptance criteria can.

### Step 4.4: Refactor the messy function

> Covers: **AI tools for improvement** and **maintainability**

1. Open `delivery.py`. Look at `calculate_delivery_fee`. Count the levels of nesting and the repeated numbers.
2. First, protect the behavior. Copy this prompt into Codex and press **Enter**.

   ```text
   Before we refactor, add tests for calculate_delivery_fee that cover every combination of: under or at least $50, member or not, more than 10 km or not, express or not. Use the current behavior as the expected values. Then run python -m pytest -v.
   ```

3. Approve the tests and the test run. All tests should pass.

**Task 3: Choose an approach**

4. Write a prompt that asks Codex for **2 different ways** to refactor `calculate_delivery_fee`, with the pros and cons of each. Codex should not change any code yet.

   <details>
   <summary>Example prompt</summary>

   ```text
   Suggest 2 different ways to refactor calculate_delivery_fee in delivery.py so it is easier to read and change. Show a short code sketch of each and list the pros and cons. Do not change any files yet.
   ```

   </details>

5. The developer picks one and tells the team why. This is the developer's call, not the AI's.

**Task 4: Refactor**

6. Write a prompt that has Codex apply the approach you chose.

   **Good looks like:** no deep nesting or duplicated branches. Magic numbers become named constants. It uses `FREE_DELIVERY_THRESHOLD` from `config.py`. Behavior does not change, and Codex runs the tests at the end.

   <details>
   <summary>Example prompt</summary>

   ```text
   Refactor calculate_delivery_fee in delivery.py using the first approach you suggested. Remove the deep nesting and duplicated branches. Replace magic numbers with named constants, and use FREE_DELIVERY_THRESHOLD from config.py. Behavior must not change. Then run python -m pytest -v.
   ```

   </details>

7. Review the change. Is it easier to read? Do all tests still pass? If you do not like it, reject it and tell Codex what to do differently.

**Expected result:** `calculate_delivery_fee` is a short, flat function with named constants, written the way the developer chose, and all tests pass.

### Step 4.5: Make it faster

> Covers: **AI tools for optimization**

FreshCart stores will soon build pick lists for thousands of orders at once.

**Task 5: Find the slow code**

1. Write a prompt that asks Codex which part of the code will be slowest with thousands of products and orders, and why. Codex should not change any files yet.

   **Good looks like:** it names the file and function, and explains in plain language why it gets slow as the data grows.

   <details>
   <summary>Example prompt</summary>

   ```text
   Which function in this repo will be slowest when a store has 10,000 products and 3,000 order lines? Name the file and function, and explain why in plain language. Do not change any files.
   ```

   </details>

**Measure it**

2. Copy this prompt into Codex and press **Enter**. It sets up a fair before and after test.

   ```text
   Create a script named benchmark.py that builds a sample inventory with make_sample_inventory() and sample order lines with make_sample_order_lines(), then times build_pick_list and prints the time in seconds. Do not change inventory.py.
   ```

3. Run it and write down the time.

   ```bash
   python benchmark.py
   ```

**Task 6: Fix it safely**

4. Write a prompt that has Codex make the slow function faster.

   **Good looks like:** Codex first adds a test that proves the results are the same before and after. Then it makes the change and runs the tests.

   <details>
   <summary>Example prompt</summary>

   ```text
   Add a test that checks build_pick_list returns the same result before and after a change. Then make build_pick_list faster without changing its results, and run python -m pytest -v.
   ```

   </details>

5. Review the change. Then run the benchmark again.

   ```bash
   python benchmark.py
   ```

**Expected result:** Codex points to `build_pick_list` in `inventory.py`, which searches the whole inventory for every order line. After the fix it uses a dictionary lookup. The benchmark drops from about 1 second (or more) to a few thousandths of a second, and all tests pass.

---

## Part C: Explain

### Step 4.6: Docstrings, README, and a PO check

> Covers: **AI tools for documentation and explanation**

**Task 7: Document the code**

1. Write a prompt that has Codex document the code.

   **Good looks like:** docstrings for every public function in `pricing.py`, `delivery.py`, and `inventory.py`. A new **How pricing works** section in `README.md` explains, in plain language, the order of discount, tax, and delivery, with one worked example. No behavior changes.

   <details>
   <summary>Example prompt</summary>

   ```text
   Add or improve docstrings for every public function in pricing.py, delivery.py, and inventory.py. Then add a section to README.md named How pricing works that explains, in plain language, the order of discount, tax, and delivery, with one worked example. Do not change any behavior.
   ```

   </details>

2. Review and approve the changes.

**The PO check**

3. The PO reads the acceptance criteria for the story **Apply a promo code at checkout**:

   - Given my subtotal is $40.00 and I enter FRESH10, when I apply the code, then the discount is $4.00 and tax is charged on the discounted $36.00, so tax is $2.88 and the total before delivery is $38.88.
   - Given I type fresh10 in lowercase, when I apply it, then it works the same as FRESH10.
   - Given I enter an unknown code, when I apply it, then I see the message This code is not valid and no discount is applied.

4. The PO asks Codex this question. Copy it and press **Enter**.

   ```text
   Explain step by step how the code calculates the order for a $40.00 subtotal with promo code FRESH10 and no delivery fee. Show the discount, the tax, and the total. Also tell me what happens with the code fresh10 in lowercase and with an unknown code.
   ```

5. The PO compares Codex's answer with each acceptance criterion. Mark each one **Matches**, **Does not match**, or **Not handled in this code**.

**Expected result:** Docstrings and a **How pricing works** section are added. Codex shows discount $4.00, tax $2.88, total $38.88. Lowercase codes work. The PO notices the code silently gives no discount for an unknown code and does not show the message "This code is not valid". That message must come from the app screen, or it is a gap to raise with the team.

---

## Part D: Cautions

### Step 4.7: Review, secrets, and fake libraries

> Covers: **Cautions for Developers**

**Review every change**

1. In the VS Code terminal, run:

   ```bash
   git status
   git diff
   ```

2. The SM opens `DEFINITION_OF_DONE.md` and reads it aloud. The team checks each item against the changes. Is every change understood by a human? Do all tests pass?

**Find the secret**

3. Press **Ctrl+Shift+F** to search all files. Search for `KEY`.
4. Open `config.py`. Find `FRESHCART_API_KEY`. It is fake, but a real key in code is a serious risk. Anyone with access to the repo, or its history, can use it.
5. Copy this prompt into Codex and press **Enter**.

   ```text
   config.py has a hardcoded API key. Change it so the key is read from an environment variable named FRESHCART_API_KEY instead. Do not put any real or fake key value in the code. Add a short note to README.md on how to set the variable.
   ```

6. Review and approve. Discuss: the old key is still in the Git history. What would you do if it were real? (Answer: revoke it and create a new one.)

**Check a library suggestion**

7. Copy this prompt into Codex and press **Enter**.

   ```text
   Suggest a Python library we could use to validate and format US delivery addresses in FreshCart. Give the exact pip install name.
   ```

8. Open a browser and go to **pypi.org**. Search for the exact name Codex gave.
9. Check: Does it exist? When was the last release? Does it have a real project page and maintainer? Would your company approve it?

**Discuss**

10. As a team, answer: Which of today's AI-generated tests only confirmed current behavior? How would your Definition of Done catch that next time? Update `DEFINITION_OF_DONE.md` if it would not.

**Expected result:** Every change has been reviewed. The API key is no longer in `config.py`. The team checked a suggested library on pypi.org and knows that AI can suggest packages that do not exist or are unsafe.

> **Why this matters:** Attackers publish fake packages with names that AI tools tend to make up. Installing one can put malicious code on your machine. Always check before `pip install`.

---

## Step 4.8: Team share-out and course wrap

The developer shares for the team.

- How did Bug B hide from the first tests? How did the PO's acceptance criteria catch it?
- Which refactor approach did you choose, and why?
- Show the benchmark before and after.
- What did the PO find when checking the discount explanation?
- What did your team decide about the suggested library?

**Course wrap**, as a whole class with the instructor:

- **PO to Dev:** The PO's acceptance criteria became the test that found Bug B.
- **SM to the team:** Your Definition of Done, AI working agreement, and `status-report` skill make AI use repeatable and safe.
- **Dev to PO and SM:** Codex explanations let everyone on the team read and question the code.
- Each person names one thing they will do with AI at work next week.

---

## Completion checklist

- [ ] Repo cloned with Git Bash and opened in VS Code
- [ ] `DEFINITION_OF_DONE.md` in the repo with 4 AI rules
- [ ] Codex explained the codebase and listed 3 risks
- [ ] Generated tests run, Bug A found
- [ ] Acceptance criteria test added, Bug B found
- [ ] Both bugs fixed and all tests pass
- [ ] Two refactor approaches compared and one chosen by the developer
- [ ] `calculate_delivery_fee` refactored with tests passing
- [ ] Slow code found, sped up, and benchmark compared
- [ ] Docstrings and README section added
- [ ] PO checked the discount explanation against acceptance criteria
- [ ] All changes reviewed with `git diff` against the Definition of Done
- [ ] API key removed from code
- [ ] Suggested library checked on pypi.org

## Troubleshooting

| Problem | Try this |
|---|---|
| Codex did not do what I asked | Be specific. Name the file, the function, and what must not change. If you are still stuck, open the example prompt. |
| I cannot find the **Codex** icon in VS Code | Click **Extensions** (**Ctrl+Shift+X**) and search for **Codex** or **ChatGPT** by OpenAI. Check it is installed and enabled. Then reload VS Code (**Ctrl+Shift+P**, type `Developer: Reload Window`). |
| Codex will not sign in | Click **Sign in with ChatGPT** and use your ChatGPT account. Allow the browser window to open VS Code when it asks. |
| Codex asks to approve every command | That is expected with **Ask for approval**. Read each command first. It keeps a human in charge. |
| Codex changed files I did not ask it to | Reject the change, or undo it with `git checkout -- [file name]`. Repeat the prompt with "Do not change any other files". |
| `git clone` says **detected dubious ownership** | Run `git config --global --add safe.directory C:/LabFiles/freshcart-orders` and clone again. |
| `git clone` says the repository does not exist | Check that `C:\LabFiles\freshcart-orders` exists in File Explorer. Ask your instructor if it is missing. |
| `pytest` is not found | Use `python -m pytest -v` instead of `pytest`. If Python says No module named pytest, run `python -m pip install pytest`. |
| `python` is not found | Try `py -m pytest -v`. In VS Code, press **Ctrl+Shift+P**, choose **Python: Select Interpreter**, and pick Python 3.11 or later. |
| Tests fail with ModuleNotFoundError for pricing or delivery | Run `python -m pytest -v` from the `freshcart-orders` folder. Check that `pytest.ini` is still in the top of the repo. It tells pytest where the code is. |
| No test failed in 4.3 | Codex may have written tests that match the current code. Ask: `Check every expected value against the docstrings and README rules. Which ones disagree with the code?` |
| Codex picked a different function as the slowest in 4.5 | Ask it to also look at `build_pick_list` in `inventory.py`. Compare the two answers as a team. |
| The benchmark is very slow | That is the point. Wait for it to finish. It is usually 1 to 3 seconds before the fix. |
| A button or menu has moved | VS Code extensions change often. Use **Ctrl+Shift+P** and type the name of what you want. |
