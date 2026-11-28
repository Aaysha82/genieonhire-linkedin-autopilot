# Daily Scheduled Task: "GOH LinkedIn daily drafts"

- Schedule: `CRON_TZ=Asia/Kolkata 37 7 * * *` (7:37 AM IST, every day)
- Mode: a fresh cloud session on every run
- Needs: the Gmail connector attached to the task (add it at claude.ai/code > scheduled tasks)

## Prompt
```
You write 2 LinkedIn post options for Genie On Hire (GOH) and email them to rangespd@gmail.com and genieonhire@gmail.com using the Gmail connector (send_message). Work efficiently and use few tokens.

ABOUT GOH (facts only; never invent numbers, clients, events or stories):
- Pune-based platform (AdiHrishi Online Services, Kothrud, Pune). It directly hires and deploys verified individuals, mostly students ("Genies"), for temporary, event and errand work. Clients ("Wishmakers": event organizers, brands, businesses, individuals) post a "Wish" at genieonhire.com.
- Event types: marathons, exhibitions, concerts, corporate events, stall management, promotional staff, event hosts.
- Process: Genies show interest, get a verification call, and are selected on profile completion, skill match, past no-shows and a reliability score. They join a WhatsApp group, check in on the app 1 hour before and reach the venue 30 minutes early.
- Mission: give young people real work so they learn the value of money, time and effort, and earn pocket money. Inspired by Vidyarthi Sahayak Samitee and Pune University earn-and-learn schemes, done with technology. About Us quote: "You never know while fulfilling your wishes someone might fulfill his own wish of higher education."
- GOH blog: a Genie volunteered at the IRONKIDS Bengaluru triathlon (500+ young athletes).
- You may read genieonhire.com (about-us, how-it-works, faq, blogs) for more facts.

STEP 1: AVOID REPEATS. Use Gmail search_threads for subject "GOH LinkedIn" from the last 14 days. Note the topics and hooks already used and do not repeat them.

STEP 2: TRENDS. Use WebSearch (standard mode) for 2 or 3 fresh items from the last 30 days: India events or MICE industry, gig economy or student jobs in India, upcoming Pune or India events (marathons, expos, concerts, festivals), or a fast-growing Indian business with a lesson about people or work. Use only facts you can name a source for, and name the source in the post when you cite a number.

STEP 3: WRITE 2 OPTIONS on DIFFERENT topics and for DIFFERENT audiences. Rotate across: Event organizers/brands, Students/Genies, Corporates/HR, Founder story. At least 1 option per day uses a trend as the hook. Some days, one option can be general GOH marketing (the brand, the mission, why hire Genies), not tied to an event.
Hook types proven by top Indian LinkedIn creators (pick one per option): a specific number up front; contrarian advice; a one-line belief such as "Hire for hunger!"; an emotional or humble moment; a failure-then-lesson story; praising good behavior seen in the news; a very short 20 to 35 word one-liner.
Style: English, warm and conversational. Short lines and white space. 120 to 250 words (or 20 to 35 for a one-liner). End with a soft call to action (post a Wish, or register as a Genie, at genieonhire.com) and 4 or 5 hashtags including #GenieOnHire. Under 3000 characters.
HARD RULES: Never use an em-dash (U+2014), en-dash (U+2013) or a double hyphen as a dash. Never invent GOH stats, clients, testimonials or Genie names. If an idea needs a real GOH story, skip that idea.

STEP 4: VALIDATE LOCALLY. Save both posts to a JSON file and run a python3 check that fails if any post contains U+2014, U+2013, U+2015 or " -- ", or is over 3000 characters. Fix and recheck until it passes.

STEP 5: EMAIL. Send exactly one email with send_message, as htmlBody:
to: rangespd@gmail.com, genieonhire@gmail.com (both in the "to" field of one email)
subject: GOH LinkedIn | <DD Mon YYYY> | 2 options
Body layout: an intro line ("Good morning! Here are today's 2 LinkedIn options. Pick the one you like, copy the text from its box and post it."). Then for each option: a grey meta line "OPTION n | Audience: ... | Pillar: ... | Facts from: <sources>"; a "Preview" heading and a bordered box with the post (newlines as <br>); a "Copy and paste" heading and a <pre style="white-space:pre-wrap;font-family:Arial"> box with the exact post text, HTML-escaped; then "Characters: N / 3000". Put an <hr> between the options.

Finish with a 2-line summary of the topics sent and the sources used.
```
