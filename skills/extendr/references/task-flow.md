# Plan complex task flows in text first

Building the wrong logic is the costliest rework: the style can be right and the whole flow still has to be rebuilt. A text plan lets the designer catch a wrong idea in one message, before anything is designed.

## When it applies
Post a plan, and wait for the designer's OK, when the work has any of these:
- more than one screen or state (empty, filled, error, result, success)
- branching (different paths for different answers)
- a multi-step tool or form (an estimator, booking, onboarding, checkout)
- interaction logic (sticky scroll, tabs, a carousel with states, an annotation describing behaviour)

A single section, a variant or a one-screen edit doesn't need it. The brief readback covers those.

## What the plan contains
Keep it short: the designer should be able to read it in under a minute.

1. **Flow:** every step from entry to exit, in order, and where each button or link lands.
2. **Screens and states:** what each one shows.
3. **Design reasoning:** one line per decision, with its source (brief line, brief note, annotation, existing page, reference). Anything without a source is marked **my addition**.
4. **Built from:** what you'll copy from existing work, and what you'll build new.
5. **Open questions:** 0–2, only what the sources can't answer.

End with a direct question ("OK to design?") and wait. Don't start designing in the same message.

## Format

```
Plan: <what you'll design>

Flow
1. <step> → <where it leads> (<source>)
2. ...

Screens and states
- <screen>: <what it shows> (<source>)

Reasoning
- <decision>: <why> (<source>)
- <decision>: <why> (my addition)

Built from: <existing parts to copy> · New: <what you'll build>
Open questions: <0–2, or "none">

OK to design?
```

## Example (an estimator)

```
Plan: price estimator, 4 steps

Flow
1. Visitor picks "home" or "apartment" and enters a postcode (brief note)
2. Answers 3 questions about the property (brief note)
3. Sees an itemised recommendation and a price range (brief note)
4. "Book a free inspection" → the contact form (brief note)

Reasoning
- Each step is its own state frame beside the page, so every screen is visible (my addition)
- Questions use the existing form fields (existing contact form)

Built from: existing form fields, buttons, nav and footer · New: result card
Open questions: none

OK to design?
```

## After the OK
- Build exactly the confirmed plan. If something has to change while building, say what and why in the handover report.
- If the designer changes the plan, post the updated flow in one line before rebuilding.
