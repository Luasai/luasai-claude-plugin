---
name: account-intelligence
description: Match a spreadsheet, CSV, CRM export or pasted list of accounts to companies in Luasai and find partners for each one. Use for lists and for writing results back to a file. For one account, just ask Luasai.
metadata:
  short-description: Match an account list and find partners
  version: "0.4.2"
---

# Luasai Account Intelligence

1. **Read the list.** Keep every row and its order. Give each row its own `input_id`. Include a website, other names and headquarters country when the file has them. They make matching more reliable. Never add a guess as if it came from the file.
2. **Find the companies.** Send the rows to `luasai_find_companies`, as many as one call allows. Rows that point to the same company stay separate in the file.
3. **Settle the rest with the user.** Where the answer offers options, show them and let the user choose. Where there's no match, ask for a website or full company name. Never pick one yourself. A failed call isn't a “no match”, so try that part once more. If it fails again, say which rows are unfinished.
4. **Match partners, if asked.** Send up to 25 accounts at a time to `luasai_match_partners` with their `input_ids`. Keep the returned order. A suggested partner has no recorded connection to the account.
5. **Hand it back.** In chat, leave Luasai's cards as they are and show the returned `chat` text under them. Where there is no card, show the answer as written. For a file, send `mode: "raw"` on every call so no cards appear, use the user's approved spreadsheet tool, keep their original columns, and add the matched company and website. If you matched partners, add the partner and country too, with a column that says “Suggested” or gives the connection. Never write a suggestion as a connection. Reopen the file to check every row is there before saying it's finished. Leave Luasai IDs out unless asked.

Never add a source, date, score or claim of proof to a connection.
