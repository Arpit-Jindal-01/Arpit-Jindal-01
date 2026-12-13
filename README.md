<sub>ISSUE Nº 01 &nbsp;·&nbsp; THE DEVELOPER ISSUE &nbsp;·&nbsp; DECEMBER 2026 &nbsp;·&nbsp; NAYA RAIPUR &nbsp;·&nbsp; FREE, AS IN SOURCE</sub>

# A R P I T .

<sub>A MAGAZINE ABOUT ONE PERSON WHO KEEPS BUILDING THINGS &nbsp;—&nbsp; EDITED, WRITTEN AND SHIPPED BY ARPIT JINDAL</sub>

---

## I build things.<br/>Sometimes they become *something.*

*Experiments, products, ideas and the occasional questionable obsession with building software.*

<table>
<tr>
<td valign="top" width="50%">

<sub>IN THIS ISSUE</sub>

**p. 02** &nbsp; [The art of turning ideas into software](#the-cover-story)<br/>
**p. 04** &nbsp; [Six apps, one kitchen](#trackza)<br/>
**p. 06** &nbsp; [Interview: the campus in one app](#sangam)<br/>
**p. 08** &nbsp; [Dispatch from a restaurant kitchen](#rms)<br/>
**p. 10** &nbsp; [Field report: watching the air](#prithvinet)<br/>
**p. 12** &nbsp; [Short takes](#short-takes)

</td>
<td valign="top" width="50%">

<sub>ALSO</sub>

**p. 13** &nbsp; [Notes from the workbench](#notes-from-the-workbench)<br/>
**p. 14** &nbsp; [The tools behind the ideas](#the-tools-behind-the-ideas)<br/>
**p. 15** &nbsp; [Bylines & milestones](#bylines--milestones)<br/>
**p. 16** &nbsp; [Why I keep building](#why-i-keep-building)<br/>
**p. ∞** &nbsp; [The back cover](#the-back-cover)

</td>
</tr>
</table>

<sub>ON THE COVER — **Arpit Jindal**, CSE student at IIIT Naya Raipur. Full stack developer · AI builder · Web3 explorer. Photographed by nobody; this magazine has no images.</sub>

<br/>

---

<sub>02 &nbsp;/&nbsp; THE COVER STORY</sub>

## The cover story

### The art of turning ideas<br/>into software

<sub>*A profile, written by the subject, who promises to be fair.*</sub>

**M**ost of what Arpit builds starts the same way: somebody describes a problem out loud, slightly annoyed, and he can't stop thinking about it. A kitchen drowning in order emails. A campus whose conversations are scattered across forty group chats. A restaurant owner doing payroll in a notebook.

What happens next is the part he likes. He works across the whole stack, from the interface to the API to the database underneath it, because the interesting decisions rarely respect those boundaries. Where does the data live? Who is allowed to see it? What happens when the internet goes away? Those questions get answered in Postgres policies and SQLite files as often as in React components.

On the side, he experiments: AI tools that score interview answers or turn plain English into SQL, smart contracts on Stellar and Midnight that make a commitment impossible to take back. Some of these become products. Some become lessons. Both count.

> *"An idea is cheap. Making it actually work is the interesting part."*

He is a student. He is also, since November, somebody's software developer, with a restaurant that runs on his code every day. He'd like more of those.

<br/>

---

<sub>04 &nbsp;/&nbsp; FEATURE &nbsp;·&nbsp; SaaS &nbsp;·&nbsp; IN DEVELOPMENT</sub>

<a id="trackza"></a>

# Six apps.<br/>Six inboxes.<br/>One kitchen.

### TrackZa, and the problem of feeding a train

Restaurants that deliver food to train passengers take orders from a crowd of aggregator apps. None of them share an API. Each one simply **emails** the kitchen, so orders live in an inbox, get missed, and money is reconciled by hand.

TrackZa reads the restaurant's Gmail every 30 seconds, read-only, and turns each email into **one standard order**. Kitchen, delivery, cash, billing, printing and platform settlements all work on that single record, so a Zoop order and a walk-in order obey exactly the same rules.

> **The clever bit** &nbsp;—&nbsp; Restaurants are kept apart by Postgres row-level security, not by trusting the frontend. The app connects as a role that *cannot* bypass it, and the migration script refuses to run if it could.

<sub>READERS FOR</sub> &nbsp; Zoop · RailRestro · Yatri Restro · RajBhog Khana · HomeBytes · Gofoodieonline · IRCTC eCatering notices<br/>
<sub>BUILT WITH</sub> &nbsp; Next.js · React · TypeScript · PostgreSQL · Drizzle ORM · Zod · IMAP · Vitest<br/>
<sub>READ IT</sub> &nbsp; **[trackza-demo.vercel.app →](https://trackza-demo.vercel.app)** &nbsp; <sub>source private</sub>

<br/>

---

<sub>06 &nbsp;/&nbsp; INTERVIEW &nbsp;·&nbsp; MOBILE + WEB &nbsp;·&nbsp; LIVE</sub>

<a id="sangam"></a>

## Sangam: *the campus in one app*

<sub>*Sangam* (n.) — a meeting point. In this case, of an entire college.</sub>

**Q. What is it?**<br/>
The campus super-app for IIIT Naya Raipur: a feed with public or anonymous posts, memes, dares, matchmaking, real-time chat and one Question of the Day for everyone.

**Q. Dares?**<br/>
Post a dare with a coin prize. Someone accepts, submits proof, and it's approved, disputed, or settled by community vote. There are coins, badges and a leaderboard to make it worse.

**Q. Who gets in?**<br/>
Only people with an `@iiitnr.edu.in` email, signed in with a one-time code. The bouncer is the login screen.

**Q. How does the Android app update?**<br/>
It's a thin Capacitor shell around the website. Every web deploy updates every installed phone on its next launch, and a new APK is only needed for native changes.

<sub>BUILT WITH</sub> &nbsp; React · Vite · Tailwind · Capacitor · Node.js · Express · TypeScript · Socket.IO · Supabase (Postgres + RLS) · Resend<br/>
<sub>DOWNLOAD</sub> &nbsp; **[sangamapp.xyz →](https://www.sangamapp.xyz/download)** &nbsp; <sub>source private</sub>

<br/>

---

<sub>08 &nbsp;/&nbsp; DISPATCH &nbsp;·&nbsp; CLIENT WORK &nbsp;·&nbsp; IN DAILY USE</sub>

<a id="rms"></a>

## Dispatch from a restaurant kitchen

### RMS — the Food Costa Restaurant Management System

<table>
<tr><td><sub>BRIEF</sub></td><td>Daily purchases, staff attendance and payroll in one tool, on the restaurant's own laptop, with the business data staying on the premises.</td></tr>
<tr><td><sub>1 NOV 2026</sub></td><td>Work begins.</td></tr>
<tr><td><sub>13 NOV 2026</sub></td><td>Installed at <b>Food Costa</b>. In daily use from that day on.</td></tr>
<tr><td><sub>15 NOV 2026</sub></td><td>Work-completion certificate, signed by the owner. First client.</td></tr>
</table>

It runs **offline**. Staff log in as Owner, Manager or Staff, enter the day's purchases (*kharcha*) from a price list imported from Excel, and pick how each was paid: cash, UPI, card or *udhaar*. Attendance feeds a payroll with advances, partial payments and pending balances, and salaries are locked behind the owner's password. Reports export as CSV; backup is one click.

> It ships as a branded Windows zip with nothing to install, carrying its own Node.js runtime, verified against official checksums. Unzip, open, work.

<sub>BUILT WITH</sub> &nbsp; React · Vite · TypeScript · Tailwind CSS · Express · SQLite<br/>
<sub>WHERE</sub> &nbsp; On one laptop in one restaurant kitchen. <sub>No public repository.</sub>

<br/>

---

<sub>10 &nbsp;/&nbsp; FIELD REPORT &nbsp;·&nbsp; ACADEMIC PROTOTYPE</sub>

<a id="prithvinet"></a>

## PrithviNet

*pṛthvī — the earth. A platform for watching it.*

Pollution data is hard for residents and officials to see, and harder to act on, in one place. PrithviNet gives four kinds of people four views of the same environmental picture:

| | sees | does |
|:--|:--|:--|
| **Citizen** | their surroundings | reports a pollution or waste concern |
| **Regional Officer** | their assigned region | reviews reports and follows up |
| **Officer** | what their role permits | supports the operational response |
| **Head Administrator** | everything | oversees every region |

Indicators such as SO₂ and oxygen levels sit on a map-based regional view, with charts and PDF export, and a citizen's report is routed to the regional team responsible. Forecasting has a place reserved for when a model and real data are wired in. The project's own README calls it a prototype, and so does this magazine.

<sub>BUILT WITH</sub> &nbsp; React · Vite · TypeScript · Tailwind CSS · Recharts · Material UI · FastAPI · SQLAlchemy<br/>
<sub>SEE IT</sub> &nbsp; **[live demo →](https://prithvinet-demo.netlify.app/)** &nbsp;·&nbsp; [repository](https://github.com/Arpit-Jindal-01/Prithvinet-E-Cell)

<br/>

---

<sub>12 &nbsp;/&nbsp; SHORT TAKES</sub>

## Short takes

**WORDOO** &nbsp;<sub>TEAM PROJECT · FLUTTER</sub><br/>
A story-world reading adventure for children aged five to ten. A DALI-aligned screening comes first, then six games in which Milo the fox rescues the Story Keepers, in English and Hindi, with speech scored on the phone and a weekly report for parents. It is a screening tool, not a diagnosis, and it says so. &nbsp;→ [team repository](https://github.com/aryanjain281005/wordoo)

**TIMELOCK PREDICTIONS** &nbsp;<sub>RUST · STELLAR SOROBAN · TESTNET</sub><br/>
A prediction market where your answer is locked on-chain until the unlock time. No changing your mind, no chickening out. Proportional payouts, 10 of 10 contract tests passing. &nbsp;→ [repository](https://github.com/Arpit-Jindal-01/TimeLock-Predictions)

**ALSO FILED** &nbsp;<sub>SMALLER PIECES</sub><br/>
[Midnight NFT Auction](https://github.com/Arpit-Jindal-01/NFT-Auction-Private), sealed bids with zero-knowledge contracts · [ConfidentialKYC](https://github.com/Arpit-Jindal-01/KYC-Midnight), private identity checks on Midnight · [GenAI Data Copilot](https://github.com/Arpit-Jindal-01/Enterprise-Gen), plain English to SQL · [AI Interview Simulator](https://github.com/Arpit-Jindal-01/Interview-Simulator), scored and explained · [Voice Changer](https://github.com/Arpit-Jindal-01/voice-changer-web), the Web Audio API, live

<br/>

---

<sub>13 &nbsp;/&nbsp; COLUMN</sub>

## Notes from the workbench

> **i.** &nbsp; Sometimes the hardest part of building software is deciding what *not* to build.

> **ii.** &nbsp; Currently learning to make the backend as interesting as the interface. Row-level security helps: it's the first database feature that ever felt like a plot twist.

> **iii.** &nbsp; Six platforms, six email formats, zero APIs. Parsing other people's emails teaches humility faster than any course.

> **iv.** &nbsp; Offline-first is a promise, not a feature. A restaurant doesn't care that the Wi-Fi is down.

> **v.** &nbsp; Not every experiment becomes a product. That's rather the point of experiments.

<br/>

---

<sub>14 &nbsp;/&nbsp; REFERENCE</sub>

## The tools behind the ideas

<sub>An index, compiled from the repositories themselves. No percentages: nobody is 87% good at Postgres.</sub>

**LANGUAGES** &nbsp; TypeScript · JavaScript · Python · C · C++ · Rust · Dart · SQL · HTML · CSS<br/>
<sub>— Rust for Soroban contracts, Dart for Wordoo, C and C++ for the problem-solving</sub>

**FRONTEND** &nbsp; React · Next.js · Vite · Tailwind CSS · Material UI · Recharts · Flutter

**BACKEND** &nbsp; Node.js · Express.js · FastAPI · Socket.IO<br/>
<sub>— Socket.IO carries Sangam's chat; FastAPI runs PrithviNet and the AI experiments</sub>

**DATABASES** &nbsp; PostgreSQL · Supabase · SQLite · MongoDB · Drizzle ORM · SQLAlchemy<br/>
<sub>— SQLite when the data must never leave the building (RMS)</sub>

**TOOLS & PLATFORMS** &nbsp; Git · GitHub · Vercel · Render · Netlify · Capacitor · Vitest

**AI & WEB3** &nbsp; LLM pipelines · NL-to-SQL · Stellar Soroban · Freighter · Midnight Compact · zero-knowledge proofs

<br/>

---

<sub>15 &nbsp;/&nbsp; RECOGNITION</sub>

## Bylines & milestones

**Nº 1** &nbsp;&nbsp; **4th** &nbsp;of 80 finalist teams &nbsp;—&nbsp; *HackBIOS 2K26*

**Nº 2** &nbsp;&nbsp; **Top 8** &nbsp;of 500+ teams &nbsp;—&nbsp; *Jigyasa, IIM Indore*

**Nº 3** &nbsp;&nbsp; **First client** &nbsp;—&nbsp; *Food Costa, November 2026. The software is still running.*

<br/>

---

<sub>16 &nbsp;/&nbsp; EDITOR'S LETTER</sub>

## Why I keep building

Dear reader,

I like the moment a thing stops being an idea and starts being used. Not launched, *used*: when somebody who never asked how it works opens it on an ordinary Tuesday because it's simply the way their day goes now.

Everything before that moment is guesswork, and I enjoy the guesswork too. But that moment is the only proof I trust, so I keep chasing it, one problem at a time, usually one I overheard.

Thanks for reading this far. Most people stop at the cover.

*— A.J.*

<br/>

---

<a id="the-back-cover"></a>

<br/>

<div align="center">

<sub>BACK COVER</sub>

## The next issue is<br/>*already in progress.*

More ideas. More experiments. More things worth building.

<br/>

**[arpitdev.live](https://arpitdev.live)**

[GitHub](https://github.com/Arpit-Jindal-01) &nbsp;·&nbsp; [LinkedIn](https://linkedin.com/in/arpit-jindal-748264389) &nbsp;·&nbsp; [jindalarpit0228@gmail.com](mailto:jindalarpit0228@gmail.com)

<br/>

<sub>A R P I T . &nbsp; ISSUE Nº 01 &nbsp;·&nbsp; SET IN WHATEVER FONT YOUR BROWSER CHOSE &nbsp;·&nbsp; NO IMAGES WERE HARMED</sub>

</div>
