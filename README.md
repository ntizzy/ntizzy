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

- **My part:** the resident and household phone pages in 25 languages (RTL included), the coordinator console and map, the reunion flow and the audit screen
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

- **My part:** top committer (139 commits): the "type anything" price checker, the live wall, the phone UX and the whole pitch and Q&A pack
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

- **My part:** the gameplay layer of the Reflex Keeper goalkeeper mode (save grades, difficulty ramp, seeded replay tests), the UI kit and the API client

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

- **My part:** most of the app: ticket parsing, refund bands, wallet, claim drafting and the final UI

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

- **Strategy:** a lockout dynamic program, opponent models built only from public lock states, and collision-aware pricing with a claim-rate damper
- **Simulator + benchmark:** 1st in 29 of 30 simulated 24-team games against cutoff bots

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
