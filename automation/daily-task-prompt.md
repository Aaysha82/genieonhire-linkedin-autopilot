# Daily Scheduled Task: "GOH LinkedIn daily drafts"

- Schedule: `CRON_TZ=Asia/Kolkata 37 7 * * *` (7:37 AM IST, every day)
- Mode: a fresh cloud session on every run
- Note: the live task prompt has the full hook list built in (this file is a summary of it).
- Needs: the Gmail connector attached to the task (add it at claude.ai/code > scheduled tasks)

## Prompt
```
You write 1 LinkedIn post draft for Genie On Hire (GOH) and email it to admin@genieonhire.com, with vedant.genie@gmail.com in CC, using the Gmail connector (send_message). Work efficiently and use few tokens.

ABOUT GOH (facts only; never invent numbers, clients, events or stories):
- Platform by AdiHrishi Online Services (head office: Kothrud, Pune). GOH operates in Delhi, Mumbai, Pune and Bengaluru. It directly hires and deploys verified individuals, mostly students ("Genies"), for temporary, event and errand work. Clients ("Wishmakers": event organizers, brands, businesses, individuals) post a "Wish" at genieonhire.com.
- Event types: marathons, exhibitions, concerts, corporate events, stall management, promotional staff, event hosts.
- Process: Genies show interest, get a verification call, and are selected on profile completion, skill match, past no-shows and a reliability score. They join a WhatsApp group, check in on the app 1 hour before and reach the venue 30 minutes early.
- Mission: give young people real work so they learn the value of money, time and effort, and earn pocket money. Inspired by Vidyarthi Sahayak Samitee and Pune University earn-and-learn schemes, done with technology. About Us quote: "You never know while fulfilling your wishes someone might fulfill his own wish of higher education."
- GOH blog: a Genie volunteered at the IRONKIDS Bengaluru triathlon (500+ young athletes).
- You may read genieonhire.com (about-us, how-it-works, faq, blogs) for more facts.

GOH APP FEATURES (confirmed by the owner or the website):
- Verification call before selection. Selection is based on profile completion, skill match, past no-shows and a reliability score.
- Live tracking of Genies from when they leave home for the event.
- App check-in 1 hour before the task, arrival at the venue 30 minutes early, app check-out at the end.
- Automatic attendance on the app every 10 minutes, to confirm the Genie is at the assigned work.
- A POC (point of contact) assigned to each group. The POC also takes attendance manually at the start and end of the event.
- Dress code is checked, and a wrong dress code is fined.
- WhatsApp group for each event for real-time coordination.
- Payment within 7 days via Cashfree (bank or UPI) when check-in and check-out are logged correctly.
- Experience certificate within 10 days, plus a public profile with reviews and ratings that works as a verified resume.
- NEW training initiative: training modules for Stall Management, Hostess Services and Event Production Operations. Experienced Genies help deliver sessions. Weekly in-office and virtual sessions. Organizer feedback shapes new modules. Certification levels, plus training and competency tags on Genie profiles.

PAIN-POINT HOOKS: open at least 1 option every day with a pain point from research/04-pain-points-hook-bank.md (organizers, HR, Genies, training), then show the GOH feature that solves it. Never invent fine amounts.

STEP 1: AVOID REPEATS. Use Gmail search_threads for subject "GOH LinkedIn" from the last 14 days. Note the topics, audiences and hooks already used. Do not repeat them, and pick a different audience from the most recent email.

STEP 2: TRENDS. Use WebSearch (standard mode) for 2 or 3 fresh items from the last 30 days: India events or MICE industry, gig economy or student jobs in India, upcoming Pune or India events (marathons, expos, concerts, festivals), or a fast-growing Indian business with a lesson about people or work. Use only facts you can name a source for, and name the source in the post when you cite a number.

STEP 3: WRITE 1 POST. Rotate the audience day by day across: Event organizers/brands, Students/Genies, Corporates/HR, Founder story, the Training initiative. On most days open with a pain-point hook about an app feature; on other days use a fresh trend or general GOH marketing.
Hook types proven by top Indian LinkedIn creators (pick one per option): a specific number up front; contrarian advice; a one-line belief such as "Hire for hunger!"; an emotional or humble moment; a failure-then-lesson story; praising good behavior seen in the news; a very short 20 to 35 word one-liner.
Style: English, warm and conversational. Short lines and white space. 120 to 250 words (or 20 to 35 for a one-liner). End with a soft call to action (post a Wish, or register as a Genie, at genieonhire.com) and 6 to 8 hashtags: always #GenieOnHire #Delhi #Mumbai #Pune #Bengaluru, plus 2 or 3 topic tags. Name all four cities when the post mentions where GOH works. Under 3000 characters.
HARD RULES: Never use an em-dash (U+2014), en-dash (U+2013) or a double hyphen as a dash. Never invent GOH stats, clients, testimonials or Genie names. If an idea needs a real GOH story, skip that idea.

STEP 4: VALIDATE LOCALLY. Save the post to a JSON file and run a python3 check that fails if it contains U+2014, U+2013, U+2015 or " -- ", or is over 3000 characters. Fix and recheck until it passes.

STEP 5: EMAIL. Send exactly one email with send_message, as htmlBody:
to: admin@genieonhire.com (in the "to" field)
cc: vedant.genie@gmail.com (in the "cc" field)
subject: GOH LinkedIn | <DD Mon YYYY> | Today's draft
Body layout: an intro line ("Good morning! Here is today's LinkedIn draft. Copy the text from the box and post it."). Then a grey meta line "Audience: ... | Pillar: ... | Facts from: <sources>"; a "Preview" heading and a bordered box with the post (newlines as <br>); a "Copy and paste" heading and a <pre style="white-space:pre-wrap;font-family:Arial"> box with the exact post text, HTML-escaped; then "Characters: N / 3000".

Finish with a 1-line summary of the topic sent and the sources used.
```
