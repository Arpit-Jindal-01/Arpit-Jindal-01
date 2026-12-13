<img src="assets/readme/entrance.svg" width="100%" alt="The entrance: a brick facade with a lit arched door and a doormat reading COME IN. The sign above reads ARPIT JINDAL — Full Stack Developer, AI Builder, Web3 Explorer. A plaque reads CSE, IIIT Naya Raipur; another reads OPEN SINCE 2026. A note: Some people collect things. I collect problems worth solving."/>

<table align="center"><tr><td>

<pre>
  BUILDING DIRECTORY                          open since 2026 · never closes
  ─────────────────────────────────────────────────────────────────────────
  RF   ROOFTOP ............ <a href="#rooftop">the wild ideas</a>
  02   SECOND FLOOR ....... <a href="#floor-02">the learning laboratory</a>
  01   FIRST FLOOR ........ <a href="#floor-01">the workshop</a>
  G    GROUND ............. <a href="#ground">things i've shipped</a>
  B1   BASEMENT ........... <a href="#basement">the failed experiments</a>
  ✉    MAILBOX ............ <a href="#mailbox">by the front door</a>
</pre>

</td></tr></table>

<img src="assets/readme/building.svg" width="100%" alt="A storybook cutaway of the whole building. Rooftop: a water tank painted EST. 2026, an unfinished machine of gears, a telescope and a person thinking. Floor 2: a chalkboard, a desk under a lamp and bookshelves. Floor 1: workshops for TrackZa, Sangam and Arpit OS, with real screenshots on their screens. Ground: Food Costa's counter with the RMS laptop, the lit front door, a gallery of glass cases for PrithviNet, Wordoo and TimeLock. Basement: boxes marked VERSION 0.1 and a machine showing 404. An outside staircase climbs the left wall; an extension is being built on the right."/>

<br/>

### ROOFTOP

<img src="assets/readme/floor-roof.svg" width="100%" alt="The rooftop, close up: the EST. 2026 water tank, a half-built machine labelled v0.0.1?, a telescope, a person with a question mark, the stair-head hut and its antenna."/>

Nothing up here is built yet. It is where things go before they deserve a floor.

- **The rest of Arpit OS.** DSA progress, academics, career, a knowledge base and an AI assistant: planned modules, and the app already says so in its own UI.
- **RMS for the next restaurant.** It was packaged as a no-install Windows zip precisely so it can be rebuilt for someone other than Food Costa.
- *Vacant lot.* <sub>(this line is reserved for an idea I haven't admitted to yet.)</sub>

<p align="right"><sub>↓ <a href="#floor-02">take the stairs to floor 02</a></sub></p>

### FLOOR 02

<img src="assets/readme/floor-02.svg" width="100%" alt="The learning laboratory: a green chalkboard with O(n log n), a small graph, BFS and SELECT ... JOIN; pinned cards for full stack, backend, AI tools, smart contracts and DSA; a person at a desk under a lit lamp; shelves of books."/>

The messy room. Everything on the chalkboard is something a real project made me learn.

| on the desk | why it's here |
|---|---|
| **Full stack** · React, Next.js, TypeScript, Tailwind | every project in this building |
| **Backend** · Node, Express, FastAPI, PostgreSQL, SQLite | TrackZa, Sangam, RMS, PrithviNet |
| **Databases that defend themselves** · row-level security | TrackZa and Sangam isolate data in Postgres, not in the UI |
| **AI tools** · LLM pipelines, AI-assisted workflows | Interview Simulator, the GenAI Data Copilot, Copilot CLI |
| **Smart contracts** · Rust on Soroban, Compact on Midnight | TimeLock, the NFT auction, ConfidentialKYC |
| **DSA** · daily practice | the chalkboard never gets fully erased |

<p align="right"><sub>↓ <a href="#floor-01">down to the workshop</a></sub></p>

### FLOOR 01

<img src="assets/readme/floor-01.svg" width="100%" alt="The workshop, three rooms: TrackZa with its real dashboard on a monitor and a toy train on a track; Sangam with its real feed on a phone and chat bubbles; Arpit OS with a kanban board and a laptop."/>

Lights on, sawdust on the floor. These are being built right now.

<table>
<tr>
<td width="58%" valign="top">

**TRACKZA** · *one kitchen board for every train-food app*<br/>
Restaurants that deliver to train passengers get orders from Zoop, RailRestro, Yatri Restro, RajBhog Khana, HomeBytes and Gofoodieonline, all by email. TrackZa reads that Gmail inbox every 30 seconds and turns each email into one standard order that runs the kitchen, delivery, cash, billing and settlements.<br/>
<sub>Next.js · TypeScript · PostgreSQL with RLS · Drizzle · Vitest</sub><br/>
→ <a href="https://trackza-demo.vercel.app">live demo</a> · <sub>source private</sub>

</td>
<td width="42%"><img src="assets/readme/trackza-dashboard.jpg" alt="TrackZa dashboard: orders today, sales today, orders waiting, cash to collect, and live orders by stage."/></td>
</tr>
</table>

**SANGAM** · *the campus super-app for IIIT Naya Raipur* — feed, anonymous posts, memes, dares with coin prizes and community voting, matchmaking and real-time chat. Sign-in by college email only. The Android app is a thin Capacitor shell, so every web deploy updates every phone.<br/>
<sub>React · Vite · Capacitor · Express · Socket.IO · Supabase · Resend</sub> &nbsp;→ <a href="https://www.sangamapp.xyz/download">sangamapp.xyz</a> · <sub>source private</sub>

**ARPIT OS** · *the building's own back office* — a personal operating system. The foundation, local-first Tasks and offline cloud sync (stages 1–3) are built; sync hasn't met a real Supabase project yet. The rest is on the roof. <sub>source private</sub>

<p align="right"><sub>↓ <a href="#ground">down to the ground floor</a></sub></p>

### GROUND

<img src="assets/readme/floor-ground.svg" width="100%" alt="The ground floor: Food Costa's restaurant counter with the real RMS purchase screen on a laptop and a chef receiving it; the lit front door with an OPEN sign; glass cases for PrithviNet, Wordoo and TimeLock; a mailbox."/>

The floor with the receipts.

<table>
<tr>
<td width="45%"><img src="assets/readme/rms-review.jpg" alt="RMS 'Check your purchase' dialog: paneer, milk, tomato and cooking oil, payment by Cash, UPI, Card or Udhaar, and a ₹614 total."/></td>
<td width="55%" valign="top">

**FOOD COSTA · RMS** · *my first client*<br/>
An offline restaurant management system, designed, built and installed at Food Costa between 1 and 13 November 2026, **in daily use there since 13 November**. Daily purchases (kharcha) with Excel price-list import, cash/UPI/card/udhaar, staff attendance and payroll with advances, Owner/Manager/Staff logins with salary locked to the owner, CSV reports and one-click backup. It runs on the restaurant's own laptop: a no-install Windows zip, all data kept on site.<br/>
<sub>React · Vite · TypeScript · Tailwind · Express · SQLite</sub>

</td>
</tr>
</table>

**In the glass cases**

- **PrithviNet** — environmental intelligence for citizens and officers: four roles, a regional map, and citizen reports routed to the right regional team. Academic prototype. <sub>React · Vite · Recharts · FastAPI</sub> → <a href="https://prithvinet-demo.netlify.app/">live demo</a> · <a href="https://github.com/Arpit-Jindal-01/Prithvinet-E-Cell">repo</a>
- **Wordoo** — a story-world reading adventure for children aged 5–10: a DALI-aligned screening, speech scored on the phone, English and Hindi, six games, a parent report. Built with a team. <sub>Flutter · Dart</sub> → <a href="https://github.com/aryanjain281005/wordoo">team repo</a>
- **TimeLock Predictions** — a prediction market on Stellar Soroban where a stake can't be taken back until the unlock time. 10/10 contract tests, testnet. <sub>Rust · Soroban · Freighter</sub> → <a href="https://github.com/Arpit-Jindal-01/TimeLock-Predictions">repo</a>
- *Storeroom:* <a href="https://github.com/Arpit-Jindal-01/NFT-Auction-Private">Midnight NFT auction</a> · <a href="https://github.com/Arpit-Jindal-01/KYC-Midnight">ConfidentialKYC</a> · <a href="https://github.com/Arpit-Jindal-01/Enterprise-Gen">GenAI Data Copilot</a> · <a href="https://github.com/Arpit-Jindal-01/Interview-Simulator">Interview Simulator</a> · <a href="https://github.com/Arpit-Jindal-01/voice-changer-web">Voice Changer</a>

<sub>**On the lobby wall:** HackBIOS 2K26 — 4th of 80 finalist teams · Jigyasa Business Quiz, IIM Indore — top 8 of 500+.</sub>

<p align="right"><sub>↓ <a href="#basement">mind the step down</a></sub></p>

### BASEMENT

<img src="assets/readme/floor-basement.svg" width="100%" alt="The basement: a single bulb over dusty boxes marked VERSION 0.1, v0.0, Portfolio/ and ArpitJindal/, a grey machine showing 404, a crossed-out blueprint, cobwebs and a mouse."/>

The drawing down here is **mostly illustrative**. The parts that are true:

| box | what's in it |
|---|---|
| `404` | TimeLock's GitHub Pages demo. My new portfolio took over that address, so the old demo stopped loading. The contract is still on testnet. |
| `Portfolio/` · `ArpitJindal/` | two repositories created with great ambition and zero commits. |
| `VERSION 0.1` | *reserved.* real failures get written up here, with what went wrong, as they're documented. |

<p align="right"><sub>↑ <a href="#rooftop">back up to the roof</a></sub></p>

### MAILBOX

<p align="center">
<a href="https://arpitdev.live"><b>arpitdev.live</b></a> &nbsp;·&nbsp;
<a href="https://linkedin.com/in/arpit-jindal-748264389">LinkedIn</a> &nbsp;·&nbsp;
<a href="mailto:jindalarpit0228@gmail.com">jindalarpit0228@gmail.com</a> &nbsp;·&nbsp;
<a href="https://github.com/Arpit-Jindal-01">GitHub</a>
<br/><br/>
<sub><i>The building never closes. There is always another floor to explore.</i></sub>
</p>
