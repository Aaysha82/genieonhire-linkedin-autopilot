# ChatGPT Prompt: System Architecture Image

Copy everything inside the box below into ChatGPT (image generation).

```
Create a clean, professional system architecture diagram (landscape, 16:9, high resolution) for a product called "GenieOnHire LinkedIn Autopilot". Style: modern flat tech diagram on a white background, rounded rectangles, thin connecting arrows with short labels, soft brand colors (deep purple #4B2E83 for core components, teal #14B8A6 for external services, amber #F59E0B for human steps, light grey #F3F4F6 for group backgrounds). Use simple line icons. All text must be crisp, correctly spelled and readable. Do not use em-dashes anywhere in the text.

Title at top center: "GenieOnHire LinkedIn Autopilot: System Architecture"
Subtitle: "Daily AI-drafted LinkedIn posts with human review"

Lay the diagram out left to right in 5 labeled columns (swimlanes):

COLUMN 1: "Inputs" (light grey group box)
- Box "genieonhire.com" (globe icon): "About, How It Works, FAQ, Blogs (facts source)"
- Box "Web Trends" (trend-line icon): "Events industry, gig economy, Pune events, growing Indian startups"
- Box "Creator Insights" (people icon): "Top 20 Indian LinkedIn creators, 6 proven hook types"
- Box "Owner Facts" (notebook icon, amber): "Real Genie stories, event numbers (added by owner)"

COLUMN 2: "Scheduler" (light grey group box)
- Box "Claude Scheduled Task" (clock icon, purple): "Runs daily at 7:37 AM IST, fresh cloud session each run"

COLUMN 3: "AI Content Engine" (large purple-outlined group box) containing 5 stacked steps connected by downward arrows, each a small numbered box:
  1. "Avoid Repeats": "Reads last 14 days of sent drafts in Gmail"
  2. "Trend Research": "Web search for 2 to 3 fresh, sourced hooks"
  3. "Write 2 Options": "Different topics and audiences: Organizers, Students, Corporates/HR, Founder story"
  4. "Quality Gate" (shield icon): "Python check: no em-dash, no en-dash, under 3000 characters, no invented facts"
  5. "Format Email": "Preview box + copy-paste box + sources"
- A small side note attached to the group: "Powered by Claude"

COLUMN 4: "Delivery" (light grey group box)
- Box "Gmail" (envelope icon, teal): "Sent from aayska214@gmail.com"
- Arrow labeled "1 email, 2 options" to
- Box "Reviewer Inbox" (inbox icon, amber): "rangespd@gmail.com"

COLUMN 5: "Human Review and Publish" (light grey group box)
- Box "Owner Review" (person with check mark icon, amber): "Picks Option 1 or Option 2"
- Arrow labeled "copy and paste" to
- Box "LinkedIn Company Page" (LinkedIn-style "in" icon, teal): "GenieOnHire posts published manually"

Feedback loop: a dashed curved arrow from "LinkedIn Company Page" back to "Creator Insights" and "Owner Facts", labeled "Learn from likes and add new facts".

Inputs arrows: arrows from all four Column 1 boxes into the AI Content Engine, labeled "facts", "hooks", "patterns", "stories". Arrow from the Scheduler to the AI Content Engine labeled "trigger daily". Arrow from step 1 to Gmail labeled "read history" (dashed, bidirectional).

Bottom legend bar with 4 color swatches: Purple = "Automated core", Teal = "External service", Amber = "Human step", Grey = "Grouping".
Bottom right footer, small text: "Human in the loop: nothing is posted without owner approval."
```

## Tips if the first image is off
- Text garbled: reply "Regenerate with fewer words per box, keep only the box titles, and make all text larger."
- Too crowded: reply "Remove the subtitle lines inside boxes and keep only titles and icons."
- Want a vertical version: replace "landscape, 16:9" with "portrait, 9:16, top to bottom flow".
