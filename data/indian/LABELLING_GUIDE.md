# Indian dataset: collection and labelling guide

This is the team's hand-collected dataset (objective O1). Target: **1,000+ public Indian Instagram accounts**, roughly half real and half fake.

## Rules

- Only **public** profiles. Look at them like a normal user, in the app or browser.
- **No scraping, no bots, no Instagram API.** Type every number by hand.
- **Never write the real username** anywhere. Use `IN_0001`, `IN_0002`, and so on.
- Each account is labelled by **two members, separately**. Don't look at each other's label first.
- If unsure, write `unsure`. Rows where the two labels differ, or either is `unsure`, are left out of training automatically.

## How to save the data

1. Copy `indian_accounts_template.csv` to `indian_accounts.csv` in this folder. Or make a Google Sheet with the same columns and download it as CSV.
2. Fill one row per account (columns below).
3. Commit `indian_accounts.csv` to the repo. It contains no usernames, so it is safe to share.

| Column | What to type |
|---|---|
| `account_id` | IN_0001, IN_0002 ... |
| `posts`, `followers`, `following` | The three numbers on the profile. Write 12.4K as 12400. |
| `has_profile_pic` | 1 = has a photo, 0 = default grey icon |
| `is_private` | 1 = private, 0 = public |
| `has_external_link` | 1 = a link in the bio, 0 = none |
| `bio_length` | Number of characters in the bio, emojis included (0 if empty) |
| `bio_indian_script` | 1 = bio has Hindi, Tamil, Telugu, Bengali or another Indian script, 0 = otherwise |
| `username_length` | Characters in the username |
| `username_digits` | How many of those characters are digits |
| `fullname_words` | Number of words in the display name (0 if empty) |
| `name_matches_username` | 1 = the display name and username clearly match, 0 = they don't |
| `label_member_a`, `label_member_b` | `real`, `fake` or `unsure` |
| `notes` | Optional, e.g. "giveaway spammer" |

Tip: for character counts, paste the bio or username into any online character counter.

## Where to look

- **Likely fake:** comments under giveaway posts, "DM for promotion" spam, followers of accounts that grew suddenly.
- **Likely real:** public accounts of friends who agree to be included, real local businesses, creators with normal engagement.

## Signs to judge by

| Fake signs | Real signs |
|---|---|
| No profile photo, or a stock or copied one | Personal photos posted over a long time |
| 0 to 3 posts | Regular posts with comments from real people |
| Follows 1,000+ accounts, very few followers | Followers and following roughly balanced |
| Username with long random digits (`priya83920174`) | Username based on a real name or business |
| Empty or spam bio ("earn daily", suspicious links) | Bio with real information |

## Splitting the work

About 350 accounts each. Member A labels their own 350 first, then the second label for each block goes to another member:

- Member 1's accounts: second label by Member 2
- Member 2's accounts: second label by Member 3
- Member 3's accounts: second label by Member 1

Running `python scripts/run_experiments.py` prints the two-labeller agreement (Cohen's kappa). The target is 0.7 or higher.
