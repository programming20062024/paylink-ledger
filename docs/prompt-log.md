# PayLink — AI Prompt Log 

# Person 1 — Requirements and Product

**Scope:** Person 1 — Requirements Pack (stakeholders, user stories, non-functional requirements, priorities)  
**Period:** 23 November 2026

> **Note:** Exact model identifiers were not recorded for these interactions; entries say so rather than guessing. Each prompt below is the text sent to the AI.

---

## P1-01 — Stakeholders

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — stakeholders  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.

Context: I am writing the requirements for PayLink, a bill-payment and wallet backend in Egypt (similar to Fawry). Customers pay utility bills (electricity, water, mobile top-up, internet) from a digital wallet, also through agents (small shops with a terminal). PayLink holds customers' money and charges a service fee per payment.

Constraints:
- Only list real stakeholders for this system.
- Keep each description to one sentence.

Output format: a table with columns: Stakeholder, What they want from the system, What worries them.
[The full project brief was pasted earlier in the same conversation.]
```

### AI output

AI returned a 12-row stakeholder table: Customer, Agent, Biller, PayLink management, Support employee, Admin / operations, Fraud and risk team, Finance and accounting, Regulator (naming the Central Bank of Egypt), Compliance and audit, Notification providers, and Development and DevOps team.

### Error found → correction

**Fixed:** I read the brief myself and listed the stakeholders by hand, then compared. The Fraud and risk team and the Compliance and audit team do not appear in the brief (it has fraud checks and an audit log as system features, not as teams), and the brief says only "regulators", not a named authority. I removed those, removed the Development team (it is us), and kept Finance and Accounting as a stated assumption because the brief never mentions it. I wrote a second prompt with my final list.

---

## P1-02 — Stakeholders, final list

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — stakeholders  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.

Context: I am writing the requirements pack for PayLink. The full brief is in this conversation. You gave me a stakeholder table earlier. I have reviewed it against the brief and decided on a final list.

Task: Rewrite the stakeholder table so that it contains ONLY these 9 stakeholders, and remove all the others:
1. Customer
2. Agent
3. Biller
4. PayLink Management / Business Owner
5. Support Employee
6. System Administrator
7. Finance and Accounting
8. Regulators
9. Notification Providers

Constraints:
- Do not add any stakeholder that is not in my list.
- Keep each description to one sentence.
- Do not name specific organizations (use "Regulators", not a named authority).

Output format: a table with columns: Stakeholder,  What they want from the system, What worries them.
```

### AI output

AI returned a table with exactly my 9 stakeholders and no named authority.

### Error found → correction

**Fixed:** the list was right, but the Biller row said the biller wants to "match them against their settlement files". I noticed this myself: the brief (section 2.2 step 9 and FR-26) says the biller sends the settlement file and PayLink compares it with its own records. I wrote a third prompt to correct that row only.

---

## P1-03 — Stakeholders, Biller row

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — stakeholders  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.

Context: This is the stakeholder table for PayLink. The brief says that the biller SENDS the settlement file and PayLink itself COMPARES it with its own records . Your Biller row wrongly said the biller matches payments.

Task: Rewrite ONLY the Biller row.

Constraints:
- Do not change any other row.
- Keep each description to one sentence.
- The biller must be described as the party that sends the settlement file, not the party that compares it.

Output format: the Biller row only, with columns: Stakeholder, What they want from the system, What worries them.
```

### AI output

AI rewrote only the Biller row: the biller wants to be paid correctly and to send PayLink a daily settlement file listing every payment it received.

### Review and verdict

**Accepted:** the row now matches the brief (the biller sends the file, PayLink compares it) and no other row changed. I pasted it into the requirements pack in place of the old row.

---

## P1-04 — User stories, FR-1 to FR-4

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-1 A customer can register and has a basic verification level (Must)
FR-2 A customer can be upgraded to verified, which raises limits (Should)
FR-3 A customer can view wallet balance (available and held) and transaction history (Must)
FR-4 A customer can top up the wallet (simulated card or agent cash) (Must)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 6 stories (US-1 to US-6): registration, upgrade to verified, balance (available and held), transaction history, card top-up and agent cash top-up. It used the 5,000 and 30,000 EGP limits and the priorities from the brief.

### Error found → correction

**Fixed:** most of the output was correct. But US-2 criterion 3 was impossible: a basic account "had already paid 6,000 EGP today" although its limit is 5,000 EGP, so that starting situation can never exist and a test could not be written from it. I wrote a second prompt to fix it.

---

## P1-05 — User stories, US-2 criterion 3

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.

Context: This is the PayLink requirements pack. The full brief is in this conversation. You wrote user story US-2 earlier.

Task: Rewrite the acceptance criteria of US-2 only.

Constraints:
- Your third criterion is impossible: a basic account has a 5,000 EGP daily limit, so it cannot have already paid 6,000 EGP. Fix it so the starting situation is possible (paid amount below the limit, new payment pushes it over).
- Keep the criterion that shows the limit changes from 5,000 to 30,000 after the upgrade.
- Use only numbers and rules from the brief.
- Do not change any other story.

Output format: the story sentence, the priority, and 3 criteria in Given/When/Then.
```

### AI output

AI kept criteria 1 and 2 and replaced criterion 3: a basic account that has already paid 4,500 EGP tries to pay a bill with a total of 600 EGP, which would bring the day to 5,100 EGP, above the 5,000 EGP limit, so the payment is rejected.

### Error found → correction

**Accepted for criterion 3:** 4,500 + 600 = 5,100 EGP, which is above 5,000, and the starting situation is now possible. I checked the arithmetic myself. But criterion 2 still used 6,000 EGP, which did not match the numbers of criterion 3, so the pair did not show clearly what the upgrade changes.

---

## P1-06 — User stories, US-2 criterion 2

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded; second chat)

### Prompt

```text
Role: You are a senior business analyst.

Context: This is the PayLink requirements pack. The full brief is in this conversation. You wrote user story US-2 earlier.

Task: Rewrite ONLY the second acceptance criterion of US-2.

Constraints:
- The second and third criteria should be a matched pair: the same situation and the same numbers, with a different result depending on the account type.
- Use these numbers: the customer has already paid 4,500 EGP today and pays a bill with a total of 600 EGP.
- For the verified account, the payment must NOT be blocked because the day total of 5,100 EGP is within the 30,000 EGP limit.
- Do not change the first or third criterion, or any other story.
- Use only numbers and rules from the brief.

Output format: the new second criterion only, in Given/When/Then.
```

Follow-up message to put the change into the story: `make this modification in the user story2`

### AI output

AI rewrote criterion 2 with the same numbers as criterion 3 (4,500 EGP already paid, 600 EGP bill, day total 5,100 EGP) for a verified account, so it is not blocked. When I asked it to apply the change, it returned the full US-2 with the new criterion 2 and the other criteria unchanged.

### Review and verdict

**Accepted:** I asked for this improvement myself. Criteria 2 and 3 now describe the same situation, blocked for a basic account and allowed for a verified one, so the test for the upgrade is clearer. I compared the final US-2 with the previous version and only criterion 2 had changed.

---

## P1-07 — User stories, FR-5 to FR-8

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-5 Every balance change creates a ledger entry; balances are computed from the ledger (Must)
FR-6 An admin can add, edit and disable billers and services (Must)
FR-7 A customer can see the list of billers and the input fields each requires (Must)
FR-8 A customer can run a bill inquiry and see the amount, fee and total before paying (Must)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 7 stories (US-7 to US-13): ledger entries for every balance change, balances computed from the ledger, adding and editing billers, disabling billers, the biller list with required fields, the bill inquiry, and the fee rules in the inquiry. The arithmetic was correct (for example 350.00 + 2.50 = 352.50 EGP and 500 + 300 - 352.50 = 447.50 EGP).

### Error found → correction

**Fixed:** US-9 criterion 3 said "only the new integration and configuration are needed, and no existing module changes". That describes code structure, which an administrator cannot observe, and it belongs to the modifiability requirement (hard case 8). I replaced it with a criterion that a newly added biller appears in the customers' biller list. The other stories were accepted after I checked the arithmetic. I also noticed that US-13 was linked only to FR-8 (see the next entry).

---

## P1-08 — User stories, US-13 FR link

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation. You wrote user story US-13 earlier and linked it only to FR-8.
Task: Fix the FR link of US-13 only.
Constraints:
- The fee rules (fixed fee, 1.5% with a minimum of 1 EGP, promotion period) belong to FR-16 in the brief, not only FR-8.
- Link US-13 to both FR-8 and FR-16.
- Do not change the story sentence, the priority or the acceptance criteria.
- Do not change any other story.
Output format: the US-13 , with the corrected FR link.
```

### AI output

AI returned US-13 linked to FR-8 and FR-16, with the same sentence, priority and three criteria, and said that only the FR link had changed.

### Error found → correction

**Fixed, then accepted:** when I checked each story against the brief, the fee rules (fixed, percentage, tiered and promotion) turned out to be FR-16, while US-13 was linked only to FR-8, so FR-16 would have looked uncovered. After the fix I compared the output with the earlier version and only the FR link had changed.

---

## P1-09 — User stories, internet fee (US-14)

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation. Our stories so far cover the fixed fee (electricity and water) in US-12 and the mobile top-up percentage fee and the promotion in US-13. The tiered internet fee is not covered yet. It belongs to FR-16.
Task: Write one new user story, US-14, for the internet fee rule.
Constraints:
- The rule from the brief: internet fee is 2 EGP for a bill amount up to and including 200 EGP, and 4 EGP for an amount above 200 EGP.
- NetCo has no live inquiry in the brief (daily batch CSV), so do not write the criteria around an inquiry screen. Write them around the fee that PayLink calculates for an internet bill payment.
- Include a boundary case at exactly 200.00 EGP and a case just above it.
- Link it to FR-16, with priority Must as in the brief.
- 2 or 3 acceptance criteria in Given/When/Then.
- Use only numbers and rules from the brief.
- Do not change any other story.
Output format: ID, linked FR, the story sentence, the priority, and the acceptance criteria.
```

### AI output

AI wrote US-14 (FR-16, Must) with three criteria: a 150.00 EGP bill has a 2.00 EGP fee, exactly 200.00 EGP has a 2.00 EGP fee, and 200.01 EGP has a 4.00 EGP fee.

### Review and verdict

**Accepted:** I noticed that none of my stories covered the tiered internet fee. I checked the three cases against the brief ("2 EGP up to 200 EGP, 4 EGP above"), including the boundary at exactly 200.00 EGP, which belongs to the lower tier. The criteria do not mention an inquiry screen, because NetCo has no live inquiry.

---

## P1-10 — User stories, FR-9 to FR-12

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-9 A customer can pay a bill from the wallet (Must)
FR-10 A repeated request with the same idempotency key returns the original result (Must)
FR-11 A payment follows the life cycle in section 2.5 and no other transitions(Must)
FR-12 Funds are held before the biller is called and released if the payment fails) (Must)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 8 stories (US-15 to US-22): paying a bill, being told the outcome, idempotency, the allowed life-cycle path, the Unknown path, refusing transitions outside the life cycle, holding funds before calling the biller, and releasing the hold when a payment fails. The arithmetic was correct (1,000.00 - 352.50 = 647.50 EGP).

### Review and verdict

**Accepted with a gap:** I compared the stories with the life cycle in brief section 2.5 and all the transitions are covered (Initiated to FundsHeld or Rejected, FundsHeld to SentToBiller, SentToBiller to Completed, Failed or Unknown, Unknown to Completed or Failed, Failed to Refunded), and the "Unknown is never refunded automatically" rule appears in US-20 and US-22. But hard case 4 from brief section 2.7 (two payments from the same wallet at the same moment, the balance covers only one) was not covered by any story, so I wrote another prompt for it.

---

## P1-11 — User stories, hard case 4 (US-23)

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation. Our stories so far cover the hold of funds (US-21) but not hard case 4 from section 2.7 of the brief.
Task: Write one new user story, US-23, for hard case 4: two payments from the same wallet arrive at the same moment and the balance covers only one.
Constraints:
- Link it to FR-12 and FR-11, with priority Must.
- Use these numbers: available balance 400.00 EGP, each payment total 352.50 EGP.
- One payment must succeed (FundsHeld) and the other must be Rejected because funds are insufficient.
- Include a criterion that the balance never goes below zero: after the hold, the wallet shows 47.50 EGP available and 352.50 EGP held.
- 2 or 3 acceptance criteria in Given/When/Then, one When each.
- Use only rules from the brief. Do not change any other story.
Output format: ID, linked FRs, the story sentence, the priority, and the acceptance criteria.
```

### AI output

AI wrote US-23 (FR-12, FR-11, Must) with three criteria: one of the two payments moves to FundsHeld and the other is Rejected, the wallet shows 47.50 EGP available and 352.50 EGP held, and the rejected payment has no hold and no request to the biller.

### Review and verdict

**Accepted:** I checked the arithmetic (400.00 - 352.50 = 47.50 EGP, and the second payment of 352.50 EGP is larger than the remaining 47.50 EGP, so it must be rejected). Exactly one payment succeeds, and the criteria do not say which one, which is right because the order of two simultaneous requests cannot be known in advance.

---

## P1-12 — User stories, FR-13, FR-14, FR-15 and FR-17

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-13 A payment that times out becomes Unknown and is re-queried by the retry rules (Must)
FR-14 The system accepts asynchronous callbacks from TopUpNet and ignores duplicates (Must)
FR-15 The system supports at least 3 billers with different formats (ElectroCo, AquaCo, TopUpNet); NetCo batch is optional (Must)
FR-17 An agent can pay on behalf of a customer and earns commission (should)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

Note: prompt drafted with Claude's help in a separate chat.

### AI output

AI produced 8 stories (US-24 to US-31): the Unknown state after the 10-second timeout, the retry rule (3 re-queries after 1, 5 and 15 minutes), accepting the TopUpNet callback, ignoring a duplicate callback (hard case 6), paying through billers with different formats, an AquaCo refusal, an agent paying for a customer, and the agent commission. The numbers followed the brief (retries at 1, 5 and 15 minutes; 40% of a 2.50 EGP fee is 1.00 EGP; 40% of a 1.50 EGP fee is 0.60 EGP).

### Error found → correction

**Accepted with one weak point:** I checked the commission arithmetic and the retry timing against brief section 2.6, and the priorities (FR-17 is Should, the others Must). But when I compared each story with the sentence of its FR, US-28 and US-29 were linked to FR-15 ("supports at least 3 billers with different formats") although US-28 was about the customer's convenience and US-29 was about releasing the hold and sending the SMS reason. I wrote another prompt to fix those links.

---

## P1-13 — User stories, FR-15 links (US-28, US-29)

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation. FR-15 says the system supports at least 3 billers with different formats (ElectroCo, AquaCo, TopUpNet). You wrote US-28 and US-29 earlier.
Task: Fix the link between these stories and FR-15.
Constraints:
- US-28: rewrite only the story sentence so that it is about supporting billers with different formats. Use "As PayLink management". Keep the priority and the three criteria unchanged.
- US-29: change the linked FRs to FR-12 and FR-22, because it is about releasing the hold and sending the SMS reason. Do not change its sentence or criteria.
- Do not change any other story.
Output format:  US-28 and US-29 only.
```

### AI output

AI rewrote the US-28 sentence so that it is about the system supporting billers with different formats (as PayLink management), changed the links of US-29 to FR-12 and FR-22, and said that nothing else changed in either story.

### Review and verdict

**Accepted:** I felt that these two stories did not translate their FR well, and the check was whether the criteria would fail if the FR's sentence were broken. For US-28 the criteria about AquaCo (3 seconds, not Unknown) and TopUpNet (accepted, not Completed until the callback) do show different formats. US-29 belongs to the hold release and the SMS reason, so FR-12 and FR-22 are the right links. I compared the output with the previous version and only the US-28 sentence and the US-29 links had changed.

---

## P1-14 — User stories, FR-18 to FR-21

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-18 Payments above the single-payment limit or the daily limit are rejected with a clear reason (Must)
FR-19 More than 5 payments in 60 seconds blocks the account for 10 minutes (Should)
FR-20 A support employee can search a payment by reference and see its full history (Must)
FR-21 A support employee can block and unblock an account(simulated card or agent cash) (Should)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 8 stories (US-32 to US-39): the single-payment range (5 to 10,000 EGP, with boundary cases at 10,000.00, 10,000.01 and 4.99), the daily limit for basic and verified accounts, the velocity rule (more than 5 payments in 60 seconds blocks the account for 10 minutes), the 10-minute block and its end, searching a payment by reference, the payment history, and blocking and unblocking an account. The arithmetic was correct (for example 4,000 + 1,500 = 5,500 EGP is above 5,000 EGP; 29,000 + 1,500 = 30,500 EGP is above 30,000 EGP). The AI ignored the stray text "(simulated card or agent cash)" that I pasted by mistake into FR-21 and wrote the stories for blocking and unblocking only.

### Error found → correction

**Fixed:** I checked the numbers against brief sections 2.6 and 3.2 and they were right, and the priorities matched (FR-19 and FR-21 are Should). But US-34 criterion 2 contradicted itself: "the account has made exactly 5 payments" and "the 5th payment is processed" cannot both be true, because the 5th payment would already have been made. The test it describes would not show that the rule blocks only MORE than 5 payments. I wrote another prompt to fix it.

---

## P1-15 — User stories, US-34 criterion 2

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation. You wrote user story US-34 earlier.
Task: Rewrite acceptance criteria 2  of US-34 only.
Constraints:
- Criterion 2 is contradictory: "has made exactly 5 payments" and "the 5th payment is processed" cannot both be true. Rewrite it so the account has made 4 payments in the last 60 seconds and the 5th payment is not blocked, because the rule blocks only MORE than 5.

* Do not change criterion 1, the story sentence, or any other story.

Output format: us 34
```

### AI output

AI rewrote criterion 2: an account that has made 4 payments in the last 60 seconds makes a 5th payment and is not blocked, because the rule blocks only more than 5 payments in 60 seconds. It returned the whole of US-34 and said that only the second criterion changed.

### Review and verdict

**Accepted:** the contradiction is gone (4 earlier payments, so the 5th is the one being processed) and the criterion now matches "more than 5 payments in 60 seconds" in FR-19. I compared the output with the previous version: criterion 1 and the story sentence are unchanged.

---

## P1-16 — User stories, FR-22 to FR-25

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-22 FR-22 A customer receives an SMS and a push message on completion and on failure (Must)
FR-23 Failed notifications are retried 3 times then marked undelivered (Should)
FR-24 An admin can edit fee and limit values without redeploying (Should)
FR-25 Every money movement and admin action is written to an audit log (Must)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 8 stories (US-40 to US-47): SMS and push on completion, SMS and push on failure, retrying a failed notification, marking a notification undelivered after 3 retries, editing fee values and limit values without redeploying, an audit record for every money movement, and an audit record for every admin action. It covered hard case 5 (the payment stays Completed when the SMS fails) and kept the priorities of the brief (FR-22 and FR-25 Must, FR-23 and FR-24 Should).

### Review and verdict

**Accepted:** I checked the priorities and the numbers against the brief (retry 3 times, the 2.50 EGP fee, the 5,000, 10,000 and 30,000 EGP limits, the 40% commission) and each FR has at least one story.

---

## P1-17 — User stories, FR-26 and FR-28

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — user stories  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst writing user stories.

Context: This is the PayLink requirements pack. The full brief is in this conversation. The stakeholders are the 9 we finalized.

Task: Turn these functional requirements from the brief into user stories:
FR-26 The system produces a daily reconciliation report from a settlement file (Should)

FR-28 An admin can view daily totals: payments, fees earned, commissions paid, failures per biller (could)

Constraints:
- Each requirement becomes 1 to 3 stories if it is large.
- Every story has 2 or 3 acceptance criteria in Given/When/Then format.
- Use the exact numbers and rules from the brief (for example 5,000 EGP basic daily limit and 30,000 EGP verified limit).
- Do not invent features or numbers that are not in the brief.
- Keep the priority (Must/Should/Could) the same as in the brief.

Output format: for each story: ID (US-1, US-2, ...), the linked FR, the story sentence ("As a ..., I want ..., so that ..."), the priority, and the acceptance criteria.

Example:
US-X (FR-9): As a customer, I want to pay a bill from my wallet so that I do not have to queue.
- Given my balance is 500 EGP and the bill is 350 EGP plus a 2.50 EGP fee, When I pay, Then the payment completes and my balance drops by 352.50 EGP.
```

### AI output

AI produced 4 stories (US-48 to US-51): the reconciliation report, settling an Unknown payment with the reconciliation result, the daily totals (payments, fees earned, commissions paid), and the failures per biller. Hard case 7 (the settlement file lists a payment that PayLink has as Failed, and the difference is flagged for support) is covered in US-48. The numbers were correct (3 payments x 2.50 EGP = 7.50 EGP; 40% of 2.50 EGP = 1.00 EGP).

### Review and verdict

**Accepted:** I left FR-27 (refund of a completed payment, Could) out of this prompt on purpose and deferred it, because Completed is a final state in brief section 2.5 and the brief does not say how a refund of a completed payment fits the life cycle. I recorded this as a decision. I checked the arithmetic and the priorities (FR-26 Should, FR-28 Could).

---

## P1-18 — Non-functional requirements

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — non-functional requirements  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a software quality analyst.

Context: This is the PayLink requirements pack. The full brief is in this conversation, including the quality targets table in section 3.4. Our user stories so far are US-1 to US-51.

Task: Write the 6 non-functional requirements from that table (Correctness, Performance, Resilience, Modifiability, Auditability, Testability) as measurable requirements.

Constraints:
- Keep the numbers exactly as in the brief: zero double charges and zero negative balances; 100 payments per second sustained for 1 minute against the mock billers; 100% of money movements have an audit record with who, when and why; at least 70% line coverage on domain logic, measured in CI.
- Do not invent any other number (for example response times).
- For each one, say HOW it will be measured: which test, report or pipeline step.
- Link each one to the related hard cases from section 2.7 and to related user stories from our list, only where the link is real.
- Give each an ID (NFR-1 to NFR-6).
- Priority: Must for all except Performance, which is Should.

Output format: a table with columns: ID, Quality, Requirement, How to measure, Related hard cases and stories, Priority.
```

### AI output

AI produced the 6 requirements (NFR-1 to NFR-6) with the numbers of the brief and a measurement method for each, linked to hard cases and user stories. It also listed points to decide: the number of parallel requests in the tests, how strict "sustained" is for the load test, which packages count as domain logic, and what "why" means for an automatic money movement.

### Error found → correction

**Fixed:** I compared every number with brief section 3.4 and they matched, and the hard-case links are right (for example hard cases 1, 4 and 6 for correctness, hard case 8 for modifiability). But NFR-2 only said the report would show the payments completed in each second. It had no pass condition, so a tester could not say whether the test passed or failed, and "completed" ignored payments that end as Failed or Rejected. I wrote a second prompt to fix it.

---

## P1-19 — Non-functional requirements, NFR-2 pass condition

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — non-functional requirements  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a software quality analyst.
Context: This is the PayLink requirements pack. You wrote NFR-2 earlier.
Task: Rewrite the "How to measure" cell of NFR-2 only.
Constraints:
- State a clear pass condition: the test passes if at least 100 payments are processed in every one of the 60 seconds.
- Say what "processed" means (for example, the payment reached a state such as Completed or Failed) and do not invent new numbers.
- Do not change any other NFR.
Output format: the nfr table after this modification .
```

### AI output

AI returned the whole NFR table with only the "How to measure" cell of NFR-2 changed: a payment counts as processed when it reaches Completed, Failed or Rejected (not while SentToBiller or Unknown), and the test passes only if at least 100 payments are processed in every one of the 60 seconds.

### Review and verdict

**Accepted:** the pass condition is clear and the numbers (100 payments, 60 seconds) come from the brief. I compared the table with the previous one and the other five rows are unchanged.

---

## P1-20 — Priorities table

**Date:** 2026-11-23  
**Author:** Person 1  
**Stage:** Requirements — priorities  
**Tools:** Claude (specific model not recorded)

### Prompt

```text
Role: You are a senior business analyst.
Context: This is the PayLink requirements pack. The full brief is in this conversation, including the functional requirements table FR-1 to FR-28 with their priorities. Our user stories are US-1 to US-51, each with a linked FR and a priority.
Task: Build a priorities table.
Constraints:
- One row per FR from FR-1 to FR-28.
- Columns: FR ID, Priority from the brief (Must/Should/Could), the user stories that cover it, and Covered (Yes or No).
- FR-27 is deliberately not covered (we deferred it). Write "No - deferred (Could)" for it.
- Flag any Must FR that has no story.
- Use only the priorities in the brief. Do not change any.
- Then add one line with the count of FRs per priority.
Output format: a table, then the count line.
```

### AI output

AI returned a 28-row table (FR-1 to FR-28) with the priorities of the brief and the stories for each FR. FR-27 was marked "No - deferred (Could)" and every other FR was marked covered.

### Error found → correction

**Fixed:** I checked the priorities against brief section 3.2 and they all matched, and every Must FR has a story. But the AI did not write the count line I asked for (it is 19 Must, 7 Should and 2 Could), so I counted it myself. The FR-27 cell also mentioned stories that I removed, and the FR-28 cell still used the numbers US-52 and US-53, so I changed them by hand to "None (deferred)" and US-50, US-51.

**Phase:** 1 — Requirements and design  
**Scope:** Person 2 — Domain & Data Design  
**Period:** 23–24 November 2026  
**Source of record:** [PayLink — Prompt Log (Google Doc)](https://docs.google.com/document/d/1_DIdJBIppVSt005AG1OU7FWIcaOpw3CODzkafIsVv10/edit)

## Purpose and review standard

This log documents how AI assisted with the PayLink domain model, database model, use-case model, and monetary convention. Entries record **what was requested**, **what the AI produced**, **what was verified**, and **what was corrected**. Generating code is not evidence that the code is correct.

> **Authenticity note:** The ERD and use-case prompts below are transcribed in full from the latest Google Doc. Earlier domain-stage prompt text could not be recovered verbatim from that document and is labeled **reconstructed**. Do not present reconstructed text as an exact historical prompt. Exact model identifiers were not recorded for all interactions; those entries say so rather than guessing.

### Deliverables referenced

- [`docs/design/domain-class.puml`](design/domain-class.puml) — UML domain class diagram.
- [`docs/design/er-diagram.puml`](design/er-diagram.puml) — Crow's Foot ERD.
- [`docs/design/use-case.puml`](design/use-case.puml) — UML use-case diagram.
- [`docs/design/money-decimal-convention.md`](design/money-decimal-convention.md) — monetary data convention.

---

## 01 — Identify domain classes and relationships

**Date:** 2026-11-23  
**Author:** Person 2  
**Stage:** Domain modeling  
**Tools:** ChatGPT (specific model not recorded)

### Prompt — reconstructed, not verbatim

> Context/Role: Act as a software engineer specializing in domain modeling. Task: identify the PayLink conceptual classes and then their associations and multiplicities using Member 1's Requirements Pack. Constraints: ledger-based wallet accounting, exact Decimal money values, no database-only or infrastructure classes, include Hold, Payment, LedgerEntry, Biller, FeeRule, Agent and auditing; mark assumptions. Expected Output: class candidate list, responsibilities, multiplicities and PlantUML class source.

### AI output

The AI identified 21 domain classes and proposed their attributes, responsibilities, and relationships across customer/account/wallet, billers, inquiries, payments, holds, ledger, status history, fees, agents, audit, notifications, and reconciliation.

### Review and verdict

**Fixed / reviewed.** Wallet Available and Held balances needed to be marked as *derived from LedgerEntry*, not separately overwritten. Cardinality assumptions and audit requirements had to be identified explicitly. The model was not treated as final merely because all classes were connected.

**Resulting artifact:** `docs/design/domain-class.puml`

---

## 02 — Refine and render the domain class diagram

**Date:** 2026-11-23  
**Author:** Person 2  
**Stage:** UML refinement and syntax validation  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — reconstructed from the documented refinement step

> Review and refine the previously generated PayLink UML Domain Class Diagram. The PlantUML code renders successfully, but the resulting diagram is too large and difficult to read. Preserve all 21 domain classes, important attributes, methods, justified relationships, multiplicities and two compositions. Move lengthy notes out of the diagram, keep financial invariants, reduce enumeration clutter, and improve layout without altering business rules. Return full valid PlantUML and assumptions.

### AI output

The refined model grouped the 21 classes into five packages and reduced expanded enumerations to four. The generated model retained 29 associations and two compositions while shortening explanatory notes.

### Error found → correction

**Fixed — syntax error and unreadable presentation.** The generated source repeatedly used `subtitle Phase 1 | Refined UML Model`, which the PlantUML renderer rejected. That directive was removed and the title was rendered using a supported multiline title. Another render displayed nearly invisible text because of incompatible light font/background settings; explicit dark text colors corrected the contrast.

**Verification:** The diagram rendered in PlantUML Online after the corrections. Rendering confirms syntax and visibility, not that every assumed business cardinality is approved.

**Resulting artifact:** `docs/design/domain-class.puml`

---

## 03 — Generate relational ER diagram

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Logical database design  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — verbatim from the latest Google Doc

Act as a database designer specializing in relational database modeling.

**Context:**

We are developing PayLink, an Egyptian digital-wallet and bill-payment backend. We have already created a UML Domain Class Diagram.

**Task:**

Generate a complete Entity-Relationship Diagram (ERD) for PayLink using PlantUML Crow's Foot notation.

**Input:**

Use the attached PayLink Requirements Pack, the original project brief, and our existing Domain Class Diagram.

**Constraints:**

1. Create at least 10 relational database tables.
2. Include customers, accounts, agents, wallets, ledger entries, top-ups, billers, biller services, payments, holds, fee rules, promotions, commissions, payment status history, notifications, audit logs, and reconciliation records where justified.
3. Identify primary keys (PK) and foreign keys (FK).
4. Show relationships with accurate cardinalities and optionality.
5. Use `DECIMAL(18,2)` for all EGP money amounts; never FLOAT, DOUBLE, or REAL.
6. Use exact decimal types for percentages and commission rates.
7. Represent Available and Held balances through ledger entries, not independently updated wallet balance columns.
8. Enforce unique idempotency keys to prevent duplicate payments.
9. Preserve payment history and immutable financial ledger records.
10. Include suitable UNIQUE, NOT NULL, CHECK, and referential-integrity constraints.
11. Ensure agent commissions are linked to qualifying payments.
12. Ensure audit records can represent both financial movements and administrative actions.
13. Do not automatically create one table per domain class; add tables only where persistence is justified.
14. Do not invent functionality beyond the requirements.
15. Keep the diagram readable by grouping related tables.
16. Clearly identify assumptions where the requirements do not specify a cardinality or implementation detail.

**Expected Output:**

1. Provide a short table listing each proposed database table and its purpose.
2. Generate a complete, valid PlantUML ER diagram using Crow's Foot relationships.
3. Use only PlantUML-supported syntax.
4. Begin with `@startuml` and end with `@enduml`.
5. Do not use the `subtitle` command.
6. List important database constraints separately.
7. Identify unresolved assumptions and map the major tables to their related FR IDs.

Ensure the PlantUML code is ready to paste directly into the online editor.

### AI output

The AI proposed **25 relational tables**, organized into seven functional areas, with primary and foreign keys, Crow's Foot relationships, payment idempotency, derived ledger balances, notification attempts, audit logs, and settlement reconciliation.

### Error found → correction

**Fixed — missing foreign key.** The ERD linked `accounts` with `payment_limit_policies` but omitted the implementing `policy_id` foreign-key attribute from `accounts`. The attribute was added. The `ledger_entries`–`audit_logs` relationship was reviewed for the requirement that each ledger entry have a corresponding audit record. Text colors were also adjusted for legibility. Database transactions, lifecycle enforcement, and financial audit completeness remain implementation controls rather than properties guaranteed by a diagram alone.

**Resulting artifact:** `docs/design/er-diagram.puml`

---

## 04 — Generate UML use-case diagram

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Actor and functional interaction modeling  
**Tools:** ChatGPT (specific model not recorded), PlantUML Online

### Prompt — verbatim from the latest Google Doc

**Context / Role**

Act as a software engineer specializing in UML Use-Case Diagrams.

We are developing PayLink, an Egyptian digital wallet and bill-payment backend.

**Task**

Generate a complete UML Use-Case Diagram using PlantUML, based on Member 1's Requirements Pack.

**Input**

Use:
1. The original PayLink project brief.
2. Member 1's Requirements Pack containing 51 user stories.
3. The existing Domain Class Diagram and ER Diagram for naming consistency.

**Constraints**

1. Identify actors from the stakeholders and user stories, distinguishing human actors from external systems.
2. Use a clearly labeled PayLink system boundary.
3. Include the important functional requirements FR-1 through FR-26 and FR-28 where applicable.
4. FR-27 is optional and has no corresponding final user story; do not include it unless justified.
5. Use `<<include>>` only for required, reusable use-case behavior.
6. Use `<<extend>>` only for genuinely optional or conditional behavior.
7. Ensure UML include and extend arrows point in the correct directions.
8. Do not model individual payment states as separate user cases.
9. Do not create separate use cases for every technical operation or database action.
10. Keep the diagram at the user-goal level rather than reproducing all 51 stories as separate use cases.
11. Preserve clear associations between each actor and their relevant use cases.
12. Avoid invented functionality.
13. If a use case is internal automated behavior, ensure it is connected appropriately rather than inventing an actor for the PayLink system itself.
14. Keep the PlantUML diagram readable by grouping related use cases.
15. Do not use the unsupported `subtitle` command.
16. Use explicit dark font colors on a light background to ensure readability.

**Expected Output**

1. First, return a table: Actor | Use Cases | Related FR IDs.
2. Then generate a complete PlantUML Use-Case Diagram, beginning with `@startuml` and ending with `@enduml`.
3. Use valid PlantUML syntax compatible with the online editor.
4. Add a short verification table mapping FR IDs to use cases.
5. Identify missing requirements, assumptions, and questionable include/extend relationships.

Do not include lengthy explanatory notes inside the diagram.

### AI output

The AI modeled Customer, Agent, System Administrator, Support Employee, Finance & Accounting, External Biller System, and Notification Provider. Use cases covered registration, top-ups, bill inquiry/payment, callbacks, unknown-payment re-query, notifications, admin configuration, support, ledger, and reconciliation.

### Error found → correction

**Fixed — use-case semantics and output count.** The notification-retry extension was clarified with a delivery-failed condition, the Finance role was connected to reconciliation for oversight, and asynchronous notification triggering was documented. The AI's summary said **30 use cases**, although its PlantUML contained **32**. This was corrected in the review.

**Resulting artifact:** `docs/design/use-case.puml`

---

## 05 — Record exact money and rounding conventions

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Architecture decision / financial data design  
**Tools:** ChatGPT (GPT-6)

### Prompt — reconstructed from the recorded request

> Final task — Money/Decimal Convention. Document the monetary standards consistently across the PayLink Domain Class Diagram and ERD: exact decimal types, EGP precision, rounding, commission calculation, signed immutable ledger postings, and derived wallet balances.

### AI output

The draft specified an application exact-decimal type (`Decimal` / `BigDecimal`), EGP amounts as SQL `DECIMAL(18,2)`, rates as `DECIMAL(9,6)`, and no `float`, `double`, or `real` for money. It proposed `ROUND_HALF_UP` and a two-decimal fee/commission convention.

### Review and verdict

**Fixed — decision status.** The review separated still-open approvals (rounding mode and precise posting conventions) from requirements question Q5 (single-payment limit based on bill amount; daily limit based on total charged) and Q8 (zero commission when the actual service fee is zero). **Caution:** in the available requirements PDF these appear in a *Proposed default* column; treat them as approved only if the team has subsequently finalized them.

**Resulting artifact:** `docs/design/money-decimal-convention.md`

---

## 06 — Review and export the prompt log

**Date:** 2026-11-24  
**Author:** Person 2  
**Stage:** Design documentation  
**Tools:** ChatGPT (GPT-6), Google Docs

### Prompt — verbatim

> Check this document structure and add my input there; you had all the prompts and output.

### AI output

The original seven-column Google Docs prompt-log table was populated with Person 2 design interactions. After the layout became difficult to read, it was redesigned into individual entries with prompts, AI output summaries, and correction verdicts. This Markdown version preserves that entry-based structure for the Git repository.

### Review and verdict

**Accepted with qualifications.** Actual full prompts are preserved where available, domain-stage reconstructions are labeled, and missing specific model identifiers are not fabricated. The log documents at least two concrete AI mistakes and their corrections.

---

## Verification checklist

- [x] Six meaningful AI-assisted interactions documented for Person 2.
- [x] At least two concrete AI mistakes and corrections documented (PlantUML `subtitle` error; missing ERD policy FK; incorrect use-case count).
- [x] Prompt text and output summaries distinguish verbatim records from reconstruction.
- [x] Artifacts cross-referenced at their intended repository paths.
- [ ] Confirm exact earlier AI model identifiers, if required for grading.
- [ ] Confirm team approval of all provisional requirements decisions.
- [ ] Add other team members' interactions to this log before final submission.

> When committing AI-authored work, mention AI assistance in the commit message or pull request description as required by the project brief. This log documents design review, not automated test success.
