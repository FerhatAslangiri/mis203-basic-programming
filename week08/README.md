## Week 08

AI Tool Used: Gemini

Prompt Used: Build the Campus Cafe Order Desk program split across main.py, cafe.py, storage.py, and data/menu.txt following the week 8 specification.
What did you change? Reviewed the generated code structure, verified all exact prompt/output strings and edge-case checks, and aligned the menu items and notes with my repository style.

Tests:
1. Discount boundary at 300 TRY: Ordered items with a subtotal of 300.00 TRY (10% discount = 30.00 TRY, total = 270.00 TRY) and a separate order at 299.00 TRY (0.00 TRY discount, total = 299.00 TRY).
2. Persistence across two runs: Placed an order in run 1, exited with quit, started a second run, and confirmed history, report totals, and updated menu stock carried over.
3. Invalid menu line and missing menu file: Added Z99|Juice|drink|10|5 to data/menu.txt and confirmed it printed a skipped-line message without crashing, then temporarily renamed data/menu.txt and confirmed the missing-file message printed cleanly.
Why three files? cafe.py holds the domain classes (MenuItem and Order) and pricing/stock rules, storage.py isolates file reading and writing via Path, and main.py handles user interaction and commands. Splitting them into three files keeps each responsibility focused and easier to read, test, and update than one long script.
