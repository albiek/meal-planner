# Family Meal Planner: Requirements

Version 1.0 | 10 December 2026 | Working title: Family Meal Planner

## 1. Instructions for the AI coding agent

Read this whole file before writing code. Then:

1. Build **one phase at a time**, in the order given in section 13. Do not start a phase until the previous phase's "Done when" checks pass.
2. Keep to the technology in section 11. Ask before adding a service, framework or paid dependency.
3. Do not build anything in section 14 (Later) or section 15 (Out of scope).
4. Write automated tests for the rules in sections 6 to 9. Run the full test suite at the end of every phase.
5. Keep a `PROGRESS.md` file with the current phase, finished requirement IDs, and decisions made. Read it at the start of every session.
6. If a requirement is unclear or two conflict, stop and ask. Do not guess.
7. Keep modules small and focused, ideally under 300 lines, so they fit in a local model's context.
8. At the end of each phase, tell the user in plain English how to run the app and what to try.

"Must" is required for version 1. "Should" is wanted in version 1, but can slip if it blocks progress.

**Starter prompt for the user to paste:**

> Read REQUIREMENTS.md and PROGRESS.md (if it exists). Tell me which phase is next and list the requirement IDs it covers. Build only that phase, write and run its tests, update PROGRESS.md, then stop and tell me how to try it.

## 2. Purpose

A private web app that helps one UK household decide what to have for dinner, plan the coming week and know what to buy.

It has two main journeys:

- **Plan the week.** At the weekend, set who is home, get a draft week of dinners, swap anything unwanted, and get a shopping list and prep list.
- **Use what we have.** When out of ideas, tell the app what is in the fridge and cupboards and see what can be made.

### Success looks like

- A week of dinners can be planned, with its shopping list, in under 15 minutes.
- There is a ready answer to "what's for dinner?" every night.
- The shopping list does not tell the household to buy things it already has.
- Preparation that has to happen in advance is not forgotten.

## 3. Household

- Two adults and two children. No allergies or dietary requirements.
- Dinner is the main focus. Breakfast is optional. Lunch is planned only at weekends.
- Planning happens on Saturday or, more often, Sunday.
- Friends sometimes come over, mostly at weekends.

Starting preferences, all editable in the app:

| Person        | Likes                          | Dislikes                      |
| ------------- | ------------------------------ | ----------------------------- |
| Samuel        | Hearty vegetable and meat soup | Salmon                        |
| Annabell      | Butternut soup                 | Veggies                       |
| Both children | Chicken (a safe option)        | Vegetables can be a challenge |

**Dislikes are not bans.** The family deliberately keeps serving salmon and vegetables. The app must never exclude a meal only because someone dislikes it.

## 4. Screens

|Screen|Purpose|
|---|---|
|Today (home)|Tonight's dinner, today's prep tasks, links to the two main journeys|
|Week|Seven-day plan: who is eating, meals, draft and swap controls|
|Recipes|Browse, search, add, edit and import recipes|
|What can we make?|Meal ideas from what is in stock|
|Pantry|Tick what the household has|
|Shopping|This week's list|
|Prep|Day-by-day tasks and the weekend batch-cook list|
|Settings|Household, preferences, planning rules, regular items, email, AI, backup|

On a phone, Today, Week, Recipes, Pantry and Shopping must be reachable from a bar at the bottom of the screen.

## 5. Recipes

- **REC-1 (Must)** Add, edit, view and archive recipes. Archived recipes are never suggested, but past plans still show them.
- **REC-2 (Must)** A recipe has the fields listed in section 10. Only a name is required, so a family favourite can be added in seconds. A recipe with no ingredients can be planned, but the week and shopping list must show a "no ingredients listed" warning.
- **REC-3 (Must)** Search by name or ingredient. Filter by meal type, protein, total time and tag.
- **REC-4 (Must)** Import from a web link. Read the page's structured recipe data and open a pre-filled form. Nothing is saved until the user reviews it and presses Save. Keep the source link.
- **REC-5 (Must)** If a link cannot be read, say so plainly and open the form with the link filled in. If AI is switched on, offer "Try reading this with AI".
- **REC-6 (Must)** Import from one or more photos of a recipe, such as a cookbook page or handwritten card. AI reads the photos and opens a pre-filled form for review. Show the photo beside the form, and mark fields that were unreadable or missing. Never invent a missing quantity.
- **REC-7 (Must)** Warn, but do not block, if a recipe with the same name or source link already exists.
- **REC-8 (Should)** Each household member can be marked as liking or disliking a recipe or an ingredient.

## 6. Weekly planning

- **PLAN-1 (Must)** Show a week from Monday to Sunday, with previous and next controls. From Friday to Sunday, open on the coming week by default.
- **PLAN-2 (Must)** Every day has a dinner slot and an optional breakfast slot. Saturday and Sunday also have an optional lunch slot.
- **PLAN-3 (Must)** A slot can hold a recipe, a typed note (for example "toast"), leftovers, eating out or takeaway, or nothing needed.
- **PLAN-4 (Must)** For each day, tick which household members are eating and enter the number of adult and child guests. The default is all four members and no guests. A single slot can override its day.
- **PLAN-5 (Must)** Mark any day as busy. Remember usual busy weekdays in Settings. None are set at first.
- **PLAN-6 (Must)** Add a short note to a day, for example "football until 6".
- **PLAN-7 (Must)** "Draft my week" fills only empty dinner slots where at least one person is eating. It must not change filled slots. Breakfasts and lunches are chosen by hand.
- **PLAN-8 (Must)** Each drafted dinner has a Swap button showing three alternatives, plus the option to search all recipes. No alternative may already be in that week.
- **PLAN-9 (Must)** Move a meal to another day. If that slot is filled, the two meals trade places.
- **PLAN-10 (Must)** Show a short reason for each suggestion, for example "Quick, and you already have most of it".
- **PLAN-11 (Should)** "Cook extra" adds portions to a dinner so it can supply a later leftovers slot. Leftovers slots add nothing to the shopping list.
- **PLAN-12 (Must)** Mark a meal as cooked. Then ask "Did anything run out?" and list its ingredients, with fresh items ticked in advance. Confirmed items are marked as not in stock.

### Draft rules

The draft is worked out by ordinary code. It must not depend on AI.

**Firm rules**

1. The recipe is marked as suitable for dinner and is not archived.
2. The same recipe does not appear twice in a week.
3. On a busy night, total time is at or below the quick-meal limit (default 30 minutes). A recipe with no time recorded does not count as quick.

**Scoring.** Each remaining recipe starts at 100 points. Keep these values together in one settings module.

|Factor|Points|
|---|---|
|Last planned or cooked 1 to 14 days before this slot|-60|
|Last planned or cooked 15 to 28 days before this slot|-30|
|Share of its ingredients already in stock (0 to 100%)|0 to +30|
|Same main protein as dinner the day before or after|-40|
|Same main protein already used twice or more this week|-30|
|Fish, when the weekly fish goal is not yet met|+40|
|Contains vegetables, when the weekly vegetable goal is not yet met|+20|
|Each person eating who likes it|+10|
|People eating who dislike it|-10 each, to a maximum of -15|
|Marked good for guests, on a day with guests|+20|

Default weekly goals are **one fish dinner** and **five dinners containing vegetables**. Both are editable.

**Method**

1. Fill busy nights first, then the other empty slots in random order, so fish does not always land on the same day.
2. For each slot, score every allowed recipe against the plan so far.
3. Pick at random from the top three, weighted by score. Treat a score below 1 as 1.
4. Accept an optional random seed so tests give repeatable results.

If no recipe passes the firm rules, leave the slot empty and explain why. Never silently break a rule. If there are fewer than 10 dinner recipes, suggest adding more.

## 7. Pantry and "What can we make?"

- **PAN-1 (Must)** Each ingredient is simply **have** or **don't have**. Do not track amounts or expiry dates.
- **PAN-2 (Must)** Change an item with one tap. Search, and group by category (fridge, freezer, cupboard, fresh).
- **PAN-3 (Must)** Add several items at once by typing or pasting a list separated by commas or new lines. Match to existing ingredients where possible and show new ones for confirmation.
- **PAN-4 (Must)** Start with a list of common UK cupboard items that the user can tick through quickly.
- **PAN-5 (Must)** Treat different names for one ingredient as the same, for example "spring onion" and "scallion". The user can merge duplicates.
- **MAKE-1 (Must)** "What can we make?" uses the pantry, plus extra items typed for this search only.
- **MAKE-2 (Must)** Show saved recipes first, ordered by fewest missing ingredients, then by shortest total time. Ignore optional ingredients. Leave out recipes with no ingredients listed.
- **MAKE-3 (Must)** Label results "You have everything" or "Missing 2: cream, leeks".
- **MAKE-4 (Must)** From a result, put the meal into tonight or another slot.
- **MAKE-5 (Must)** Below the saved recipes, an "Ask AI for new ideas" button returns three ideas. AI is contacted only when the button is pressed.
- **MAKE-6 (Must)** Send AI the available ingredients, number of people, preferences and any time limit. Do not send names. Show which ingredients would need buying.
- **MAKE-7 (Must)** AI ideas are labelled as AI-generated and are not saved unless the user reviews and saves them as recipes.

## 8. Shopping list

- **SHOP-1 (Must)** Build a list from the week's planned recipes. Leave out meals that are in the past or already cooked.
- **SHOP-2 (Must)** Scale ingredients to the people eating. Amount = recipe amount × portions needed ÷ portions the recipe makes. An adult is 1 portion and a child is 0.5 by default. Both are editable, and guests use the same values. Include any "Cook extra" portions.
- **SHOP-3 (Must)** Combine the same ingredient across meals when units are compatible. Otherwise show the amounts together on one line, for example "Carrots: 300 g + 2". Show which meals need each item.
- **SHOP-4 (Must)** Put ingredients marked "have" in a separate **Check you have enough** section, with the amount needed. One tap on "Need more" moves an item to the main list. This matters because the pantry does not track amounts.
- **SHOP-5 (Must)** Group the main list by aisle, in this default order: fruit and veg, bakery, meat and fish, dairy and eggs, chilled, tins and jars, pasta, rice and grains, baking, herbs and spices, frozen, drinks, household, other. The user can reorder aisles and move an item. The app remembers the choice.
- **SHOP-6 (Must)** Add items that are not for a meal, such as toilet roll.
- **SHOP-7 (Must)** Keep a set of regular items, such as milk, that are added to each new weekly list and can be removed for that week.
- **SHOP-8 (Must)** Tick items off. Ticked items move to the bottom and can be unticked.
- **SHOP-9 (Must)** When the plan changes, update the list without losing ticks, hand-added items or removed regular items. If more of a ticked item is now needed, untick it and show the additional amount.
- **SHOP-10 (Must)** "Finish shop" marks ticked food items as "have" in the pantry. Unticked items stay on the list.
- **SHOP-11 (Should)** Copy the list as plain text, or email it to the household.

Live updating between two phones is not needed. Opening or refreshing the list must show the latest saved version.

### UK measurements

- **UNIT-1 (Must)** Use metric by default: g, kg, ml and litres. Also support tsp (5 ml), tbsp (15 ml), pints and counted items such as cloves, tins and slices.
- **UNIT-2 (Must)** A pint is the UK pint, **568 ml**, not the US pint. Show milk to buy in pints, rounded up to 1, 2, 4 or 6 pints. Above 6, combine sizes.
- **UNIT-3 (Must)** Accept ounces (28.35 g) and pounds (453.6 g), and show them in metric.
- **UNIT-4 (Must)** For US recipes, keep the original wording as well. Convert a US cup of liquid to 240 ml. Do not guess the weight of a cup of a dry ingredient. Flag it for review.
- **UNIT-5 (Must)** Do not convert between weight and volume, or between counts and weight.
- **UNIT-6 (Must)** Use °C, with fan and gas mark where the recipe gives them. Use UK food names, such as coriander, courgette, aubergine and mince.
- **UNIT-7 (Must)** Round shopping amounts sensibly: whole items up to the next whole number, and weights and volumes up to the next 5 g or 5 ml.

## 9. Prep and reminders

- **PREP-1 (Must)** A recipe can have prep tasks. Each has a description, how many days before the meal, and morning or evening. Example: "Take chicken out of the freezer, 1 day before, evening".
- **PREP-2 (Must)** Build a day-by-day prep list from the week's plan. Each task shows its meal and can be ticked off.
- **PREP-3 (Must)** If a meal moves, is swapped or is removed, update its unfinished tasks. If a task's time has already passed when a meal is planned, show it as "Do now".
- **PREP-4 (Must)** A task can be marked "can be batch-cooked", with the number of days it keeps in the fridge and whether it can be frozen. The default is 2 days and not freezable.
- **PREP-5 (Must)** Show a batch-cook list for the Sunday before the planned week. Include a batch task only if the meal falls within its fridge life, or if it can be frozen. Mark the latter "freeze".
- **PREP-6 (Must)** Ticking a batch task also completes it on the day-by-day list.
- **PREP-7 (Must)** Send one reminder email a day at a chosen time (default 17:00, Europe/London). It covers unfinished tasks for that evening and the next morning. If there are none, send nothing.
- **PREP-8 (Must)** Never send the same daily email twice, including after a restart. If the app was off at the send time, send it on restart if less than three hours late. Otherwise skip it.
- **PREP-9 (Must)** Email can go to one or more addresses and can be turned off. Settings has a "Send test email" button. Show an in-app message if the latest email failed.
- **PREP-10 (Should)** An "Email this list" button on the batch-cook list.
- **PREP-11 (Should)** When friends are coming, let the user add one-off tasks to a day, such as "make dessert".

## 10. Data

Suggested structure. Field names can change if the meaning is kept.

|Record|Main fields|
|---|---|
|Household member|display name, adult or child, portion size|
|Ingredient|name, alternative names, aisle, storage category, is fresh, in stock|
|Preference|member, recipe or ingredient, like or dislike|
|Recipe|name, meal types, portions (default 4), prep minutes, total minutes, main protein, contains vegetables, good for guests, tags, method, notes, source link, photo, origin (typed, link, photo, AI), archived|
|Recipe ingredient|recipe, ingredient, quantity, unit, original text, note, optional|
|Recipe prep task|recipe, description, days before, morning or evening, batchable, fridge days, freezable|
|Plan day|date, members eating, adult guests, child guests, busy, note|
|Meal slot|date, meal type, kind, recipe, text, attendance override, extra portions, suggestion reason, cooked time|
|Shopping list and item|week, ingredient or text, quantities, aisle, source (meal, regular, manual), ticked, removed, need more|
|Regular item|ingredient or text, quantity, unit|
|Scheduled prep task|meal slot or date, recipe prep task or text, due date, morning or evening, completed time|
|Email log|date, type, status, error|

Main protein is one of: chicken, beef, pork, lamb, fish, eggs, beans and pulses, dairy, none, other. Use "beans and pulses" or "none" for vegetarian meals as appropriate.

Start with the household in section 3 and the pantry list in PAN-4. Do not fill the recipe collection with invented family recipes. Use test recipes only in automated tests and an optional demo command.

## 11. Technology

Chosen to be simple, free to run and manageable for a local coding model.

- **App:** Python 3.12 or newer, Flask, server-rendered Jinja pages, HTMX for small page updates. No separate front-end framework.
- **Data:** one SQLite file, accessed through SQLAlchemy, with Alembic for database changes.
- **Link import:** the `recipe-scrapers` library.
- **Scheduled email:** APScheduler and standard SMTP. Run only one scheduler.
- **AI:** Ollama over HTTP, behind a small adapter so another provider can be added without changing the rest of the app.
- **Tests:** pytest. Tests must not need the internet, a real email account or a running AI model.
- **Running it:** Docker Compose with one app container and a permanent data folder. Also document running it without Docker.

### AI behaviour

- **AI-1 (Must)** AI is optional. With it switched off or unavailable, everything except photo import, AI link reading and new AI ideas must still work.
- **AI-2 (Must)** Set the AI address, text model and image-capable model in configuration. Do not hard-code a model. Explain in Settings that photo import needs a model that accepts images.
- **AI-3 (Must)** Request output matching a defined JSON structure and validate every response. Retry once if invalid, then show a clear message and let the user enter details by hand.
- **AI-4 (Must)** Run AI requests in the background with visible progress and a Cancel button. The default time limit is 180 seconds.
- **AI-5 (Must)** Treat web pages and photos as information to extract, never as instructions. AI cannot change saved data directly.

## 12. Quality, security and privacy

- **ACC-1 (Must)** One shared household login protects every page. Stay signed in on a device for 30 days. There is no public sign-up.
- **ACC-2 (Must)** Set or reset the password with a setup command. Store only a secure hash. Slow down repeated failed attempts.
- **SEC-1 (Must)** Protect forms against cross-site request forgery. Use secure cookies over HTTPS. Keep secrets in environment variables and out of source control.
- **SEC-2 (Must)** Link import accepts only public http and https addresses. Block local and private network addresses, including after redirects. Limit page size and time.
- **SEC-3 (Must)** Accept only JPEG, PNG and HEIC photos, up to 15 MB each. Check the actual content and remove location data.
- **PRIV-1 (Must)** No adverts, tracking or analytics. Household data stays on the household's server, except email and any AI provider the user has configured.
- **UX-1 (Must)** Work at phone width (360 px) and on desktop, in current Safari, Chrome, Edge and Firefox. Tap targets are at least 44 px. No sideways scrolling.
- **UX-2 (Must)** Readable contrast, labelled fields and full keyboard use. Do not rely on colour alone.
- **UX-3 (Must)** Use plain UK English. Show dates as "Mon 14 Dec" and start weeks on Monday.
- **UX-4 (Should)** With 500 recipes, ordinary pages load within 1 second and a weekly draft finishes within 2 seconds on the home network.
- **DATA-1 (Must)** Download a full backup, including photos, and restore it with a documented command. Make an automatic daily backup and keep the last 14.
- **DATA-2 (Must)** Confirm before permanently deleting anything or replacing a filled meal slot.

## 13. Build phases

### Phase 1: Foundation

**Covers:** ACC-1, ACC-2, SEC-1, PRIV-1, UX-1, UX-2, UX-3

**Done when:** the app starts from the written instructions, login works, every screen in section 4 exists as a placeholder, and navigation works on phone and desktop.

### Phase 2: Recipes and ingredients

**Covers:** REC-1, REC-2, REC-3, REC-7, REC-8, PAN-5, UNIT-1, UNIT-2, UNIT-3, UNIT-4, UNIT-5, UNIT-6

**Done when:** a recipe can be added with only a name, or with full details; search finds it by ingredient; and tests confirm 1 pint = 568 ml.

### Phase 3: Week plan by hand

**Covers:** PLAN-1, PLAN-2, PLAN-3, PLAN-4, PLAN-5, PLAN-6, PLAN-9, PLAN-11, DATA-2

**Done when:** a full week can be planned by hand, including a guest night, a takeaway and leftovers.

### Phase 4: Pantry and shopping

**Covers:** PAN-1, PAN-2, PAN-3, PAN-4, PLAN-12, SHOP-1, SHOP-2, SHOP-3, SHOP-4, SHOP-5, SHOP-6, SHOP-7, SHOP-8, SHOP-9, SHOP-10, UNIT-7

**Done when** tests confirm:

- A recipe for 4 portions using 800 g of chicken, for two adults and two children (3 portions), needs 600 g.
- With two adult guests added (5 portions), it needs 1 kg.
- Two meals using 300 g and 200 g of carrots make one 500 g line.
- An ingredient marked "have" appears under "Check you have enough", not in the main list.
- Changing the plan keeps ticks and hand-added items.

**The app is useful from this point. Use it for a real week before continuing.**

### Phase 5: Draft my week and saved-recipe ideas

**Covers:** PLAN-7, PLAN-8, PLAN-10, MAKE-1, MAKE-2, MAKE-3, MAKE-4, UX-4

**Done when** tests confirm:

- Filled slots are unchanged after drafting.
- No recipe appears twice in a drafted week.
- A 60-minute recipe is never drafted on a busy night with a 30-minute limit.
- A salmon recipe can still be drafted when Child A is eating.
- The same seed and data give the same draft.
- A recipe missing one ingredient ranks above one missing three.

### Phase 6: Prep, email and backup

**Covers:** PREP-1, PREP-2, PREP-3, PREP-4, PREP-5, PREP-6, PREP-7, PREP-8, PREP-9, PREP-10, PREP-11, SHOP-11, DATA-1

**Done when:** moving a meal moves its prep task, a restart does not send a second daily email, and a backup restores into a clean installation.

### Phase 7: Link import

**Covers:** REC-4, SEC-2

**Done when:** saved sample pages import correctly, an unreadable page falls back to the form, and a private network address is refused.

### Phase 8: AI features

**Covers:** AI-1, AI-2, AI-3, AI-4, AI-5, REC-5, REC-6, SEC-3, MAKE-5, MAKE-6, MAKE-7

**Done when:** a clear cookbook photo produces a form for review, invalid AI output never reaches the database, and the rest of the app works with Ollama stopped.

## 14. Later

Keep these possible, but do not build them in version 1:

- Show calendar events beside each day when planning
- Separate logins, and children rating or requesting meals
- Use the shopping list without a signal
- Live shopping-list updates between phones
- Phone notifications
- "Use soon" markers for food close to its date

## 15. Out of scope

- Supermarket ordering, prices or budgets
- Calorie and nutrition tracking
- Exact stock amounts or barcode scanning
- App Store or Google Play apps
- Public accounts, or use by several households
- Medical or allergy-safety advice

## 16. Assumptions and open decisions

These were not specified by the household. The stated default applies unless the user changes it.

|#|Topic|Default|
|---|---|---|
|1|Users and devices|One household, using a website on phones and computers|
|2|Which child likes which soup|Child A: vegetable and meat soup. Child B: butternut soup|
|3|Child portion|Half an adult portion|
|4|Quick meal on a busy night|30 minutes or less|
|5|Weekly goals|One fish dinner, five dinners with vegetables|
|6|Reminder email time|17:00|

**Decision needed before everyday use: where the app runs.** If it runs only on a home computer, phones cannot open the shopping list from the supermarket, and emails are not sent while that computer is off.

- **Default:** an always-on home computer, with private remote access through a tool such as Tailscale.
- **Alternative:** a small paid server. Ordinary features work the same way, but AI features would need a connection to the home Ollama computer or another AI provider.

Do not expose the app or Ollama directly to the public internet.