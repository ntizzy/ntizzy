<div align="center">

```
 _   _    _    __  __    _    _   _   _____ _____        ___    ____  ___
| \ | |  / \  |  \/  |  / \  | \ | | |_   _|_ _\ \      / / \  |  _ \|_ _|
|  \| | / _ \ | |\/| | / _ \ |  \| |   | |  | | \ \ /\ / / _ \ | |_) || |
| |\  |/ ___ \| |  | |/ ___ \| |\  |   | |  | |  \ V  V / ___ \|  _ < | |
|_| \_/_/   \_\_|  |_/_/   \_\_| \_|   |_| |___|  \_/\_/_/   \_\_| \_\___|
```

**Computing @ Imperial College London. Production ML, live-demo agents, and trading.**
I ship models to production, build agents that work live on stage, and trade with the same discipline.

<p>
  <img src="https://img.shields.io/badge/Build%20Circuit%2026-WINNER-f59e0b?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Millennium%20%C3%97%20AmplifyME-1st%20of%2020-16a34a?style=for-the-badge" />
  <a href="https://github.com/ntizzy/gresearch-trading-game"><img src="https://img.shields.io/badge/G--Research%20Quant%20Challenge-1st%20(Round%201)-2563eb?style=for-the-badge" /></a>
</p>

</div>

---

## Recent hackathon builds

<table>
<tr>
<td width="50%" valign="top">

### [Aftershock](https://github.com/ntizzy/aftershock) · Build Circuit 26
**Winner, Voice & Video Agents track (team of 3).**
After an earthquake, voice agents account for every resident and get each displaced family to a safe bed, in their own language.

```
 [ VOICE ]----[ ALLOCATE ]----[ BRIEF ]
  25 langs     atomic holds    lip-synced
  roll call    live re-plan    video
```

- Browser voice agent (ElevenLabs) runs the roll call in 25 languages and writes to Postgres through structured tool calls to Supabase Edge Functions
- Allocation engine proposes rooms under hard constraints (capacity, wheelchair access, pets); an atomic `hold_room()` in Postgres stops double-booking, and realtime pushes every change to the coordinator map
- Briefings rendered as ElevenLabs audio plus a VEED lip-synced video in the warden's voice
- Supabase Postgres + realtime + Edge Functions, ElevenLabs voice agent

`TypeScript` `React` `Supabase` `ElevenLabs`

</td>
<td width="50%" valign="top">

### [Clawback](https://github.com/ntizzy/clawback) · NS27 Arctic Express
**One-day build, 200 hackers, 1,500+ applicants (team of 4).**
Shows a phone customer what their operator charges *new* customers for the same plan, then sells the dated proof for 20% of the gap.

```
 [ SEARCH ]--->[ VERIFY ]--->[ PAY ]
  Keenable      quote must    CREEM
  live fetch    match verbatim checkout
```

- Keenable search + fetch reads operators' live new-customer prices; Claude extracts the price and quote, then code checks the quote appears verbatim on the page before it is shown
- CREEM checkout priced at 20% of the proven gap; webhooks mint single-use discount codes so the next user's proof pack is free
- Redis room state drives a live wall where verified quotes land on a price ladder in real time
- An LLM reads the price, then code checks the quote word for word before it's shown

`TypeScript` `Next.js` `Claude` `CREEM` `Keenable`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Kinetic Ring](https://github.com/ntizzy/kinetic-ring) · Hackathon build
**Webcam motion sports with an AI coach (team project).**
Box, keep goal or fight a friend with just a laptop webcam. Every punch becomes a row in Snowflake.

```
 [ POSE ]---->[ GAME ]---->[ SNOWFLAKE ]
  MediaPipe    three.js     Cortex coach
  web worker   rules        dashboards
```

- MediaPipe pose runs in a Web Worker; jab, cross, hook, uppercut, block, slip and duck are classified live from 3D landmarks and rendered in three.js
- Online 1v1 over a WebSocket relay with 4-letter room codes; seeded whole-shootout replay tests for the goalkeeper mode
- Game events batched into Snowflake; Dynamic Tables feed a Cortex `AI_COMPLETE` coach card (schema-validated JSON, grounded in a drill library via Cortex Search) and a Streamlit dashboard

`TypeScript` `three.js` `MediaPipe` `Snowflake`

</td>
<td width="50%" valign="top">

### [Delay Repay Bot](https://github.com/ntizzy/delay-repay-bot) · Corgi Cafe hack
**Theme: save time.**
UK rail passengers are owed money for late trains but rarely claim. Paste an e-ticket email, get a finished claim in one tap.

```
 [ TICKET ]--->[ DELAY ]--->[ CLAIM ]
  regex parse   refund band   drafted
```

- Regex parser (with an LLM fallback) pulls operator, route, times, price and booking reference out of e-ticket emails
- Delays matched against the timetable and Delay Repay bands (15-29 min 25%, 30-59 50%, 60+ full single, 120+ full return) applied as pure functions shared by every screen, so totals and claims can't disagree
- Drafts a ready-to-submit claim with the booking ref, delay, amount and 28-day deadline

`TypeScript` `React` `Tailwind` `Replit`

</td>
</tr>
</table>

---

## Quant

### [G-Research Trading Game](https://github.com/ntizzy/gresearch-trading-game) · G-Research Quant Challenge
**1st of 40 teams in Round 1 (2,000+ applicants).**
Every round all teams are offered the same random reward; taking it locks you out for 15 rounds, and if two teams take it, nobody gets paid.

```
 [ DP ]-------->[ READ ]-------->[ PRICE ]
  optimal        opponents from   reward x P(nobody
  stopping       lock changes     else claims it)
```

- Lockout dynamic program: accept X only if X > d[n] = V[n-1] - V[n-16], the value of the rounds a lockout costs; the threshold falls as the game ends
- Opponent models from public state only: free at t-2 and locked at t-1 means they claimed, giving each opponent's P(claim | reward) in reward bins
- Rewards priced as X * P(no free opponent claims it), with the DP refitted on these values and a claim-rate damper when claims keep colliding
- Own simulator of the collision rule: 1st in 29 of 30 simulated 24-team games against cutoff bots

`Python` `dynamic programming` `game theory`

---

## Work

```
 > NewDay        Software & ML engineering intern (Mar - Sep 2026)
                 deployed a LightGBM credit-risk model on AWS SageMaker, CI/CD to DEV/UAT/PROD,
                 Airflow-scheduled daily scoring; built a RAG assistant over approved copy (FastAPI, SSE)
 > A* AI         Lead AI developer (Dec 2025 - Jun 2026), product at £5k+ MRR
 > Queen's Tower Capital   trader: top P&L of 8, +13.7% in 13 trading days
```

## Markets and competitions

| | |
|---|---|
| Millennium × AmplifyME Trading Simulation | **1st of 20 teams**, highest P&L (Nov 2026) |
| [G-Research Quant Challenge](https://github.com/ntizzy/gresearch-trading-game) | **1st of 40 teams**, Round 1 (2,000+ applicants) |
| Imperial AI Hackathon poker bot | **Final table** of 200+ teams (8-max NLHE engine, Python) |
| Build Circuit 26 | **Winner**, Voice & Video Agents track |

---

## Stack

<p>
  <img src="https://skillicons.dev/icons?i=python,ts,react,nextjs,postgres,supabase,aws,docker,git,githubactions,threejs,haskell&theme=dark" />
</p>

<p>
  <img src="https://img.shields.io/badge/ML-LightGBM%20%C2%B7%20SageMaker-111827?style=flat-square" />
  <img src="https://img.shields.io/badge/Data-Snowflake%20%C2%B7%20Airflow-29b5e8?style=flat-square" />
  <img src="https://img.shields.io/badge/LLM-RAG%20%C2%B7%20agents-7c3aed?style=flat-square" />
  <img src="https://img.shields.io/badge/Quant-trading%20%C2%B7%20stat%20arb-16a34a?style=flat-square" />
</p>

---

## Stats

<div align="center">
<img height="170" alt="Stats" src="https://github-readme-stats.vercel.app/api?username=ntizzy&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117&count_private=true&include_all_commits=true" />
</div>

---

## Currently

```
 > studying   BEng Computing, Imperial (2026 - 2029)
 > trading    at Queen's Tower Capital (Queen's Tower Exchange)
 > building   the next hackathon project, and the one after that
 > ask me     production ML, voice agents, poker bots, market making
```

<p>
  <a href="https://github.com/ntizzy"><img src="https://img.shields.io/badge/GitHub-ntizzy-181717?style=for-the-badge&logo=github" /></a>
</p>
