# GenieOnHire LinkedIn Autopilot

Daily AI-drafted LinkedIn posts for [Genie On Hire](https://genieonhire.com), with human review before anything is published.

## How it works
1. A Claude scheduled task runs every day at 7:37 AM IST, in a fresh cloud session.
2. It checks the last 14 days of sent drafts so topics don't repeat, and searches the web for fresh trends.
3. It writes 2 options on different topics for different audiences: event organizers, students/Genies, corporates/HR and the founder story.
4. A local Python check rejects em-dashes, en-dashes and posts over 3000 characters.
5. One email goes to the reviewers (rangespd@gmail.com and genieonhire@gmail.com), with a preview and a copy-paste box for each option.
6. The owner picks one option and posts it on LinkedIn by hand.

## Repository layout
| Path | What it is |
|---|---|
| `research/01-business-snapshot.md` | Business model from genieonhire.com (facts only, with gaps listed) |
| `research/02-india-creators-shortlist.md` | First shortlist of Indian creators |
| `research/03-creator-analysis-and-idea-bank.md` | Top 20 Indian creators, hook patterns, market trends, the GOH idea bank |
| `research/04-pain-points-hook-bank.md` | 100 pain-point hooks mapped to GOH app features and the training initiative |
| `research/india_creators.json` | Raw creator stats (source: MagicPost India ranking) |
| `scripts/build_email.py` | Validator + email builder: `python3 scripts/build_email.py drafts/<file>.json out` |
| `drafts/` | Sent drafts (JSON) |
| `automation/daily-task-prompt.md` | The exact instructions the scheduled task runs |
| `docs/chatgpt-architecture-image-prompt.md` | Prompt to generate the architecture diagram in ChatGPT |

## Rules
- No em-dash or en-dash anywhere in posts.
- Never invent GOH stats, clients, testimonials or Genie names.
- English, warm and conversational.
