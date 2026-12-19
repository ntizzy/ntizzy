<div align="center">

<img src="assets/hero.svg" width="100%" alt="Final table. Naman Tiwari, holding ace-king. Computing at Imperial, quant trader, hackathon builder. Seat 1, London, final-table finish against 200+ bots." />

<a href="https://www.linkedin.com/in/naman-tiwari-906935326/"><img src="assets/chip-linkedin.svg" width="200" alt="LinkedIn" /></a>
<a href="https://github.com/ntizzy?tab=repositories"><img src="assets/chip-repos.svg" width="200" alt="Repos" /></a>

</div>

<img src="assets/player.svg" width="100%" alt="Player HUD for ntizzy, seat 1. Seat: quant trader/researcher at Queen's Tower Capital. Game: systematic trading, production ML, agents. School: BEng Computing, Imperial College London. Past tables: NewDay AI/ML/data engineering, A* AI lead AI developer. Off the felt: cricket and football 1st XI, surfing. Stats: +13.7% in 13 days at QTC; 1st of 20 at Millennium; 1st of 40 at G-Research; final table against 200+ bots; 10k+ A* AI users." />

## ♠ Chip count · my career as a tournament

<img src="assets/chipcount.svg" width="100%" alt="Chip stacks growing level by level since December 2025. L1 A* AI, lead AI developer, 15 people. L2 NewDay, data engineering intern. L3 NewDay, ML engineering intern, model in production. L4 NewDay, AI engineering intern, RAG evals. L5 Queen's Tower Capital, 1 of 8 first-years. L6 G-Research 1st of 40 and Millennium 1st of 20. L7 Build Circuit 26, 1st in the Voice and Video track. L8 NS27 Arctic Express, picked from 1,500+." />

## ♥ Hand history · hackathons and competitions

| Date | Table | How I played it | Finish |
|---|---|---|---|
| Nov 2026 | **Millennium × AmplifyME** live trading sim · 20 teams picked from 500+ | Golden-cross trend-following; filtered false breakouts in sideways markets, cut size and tightened stops around macro news | 🏆 **1st of 20 on P&L** |
| Nov 2026 | **G-Research London Quant Challenge** · 40 teams from 2,000+ | Lockout DP for an optimal-stopping game, opponent-claim model from public state · [solver notes below](#-solver-notes--g-research-trading-game) | 🏆 **1st of 40, Round 1** |
| Nov 2026 | **Imperial AI Hackathon** poker bots · Jane Street & Optiver · 200+ teams | 8-max NLHE agent under a 10 ms limit: O(1) bitwise 7-card evaluator (49,205 rank keys, 8,192 flush masks), 2,000 Monte Carlo equity trials in <1 ms, Beta-Binomial opponent ranges | 🃏 **Final table** |
| 28 Nov 2026 | **Build Circuit 26** · Deen Developers, London · team of 3 | [`aftershock`](https://github.com/ntizzy/aftershock): ElevenLabs voice agents roll-call 340 residents in 133 households in 25 languages via tool calls to Supabase Edge Functions; an atomic `hold_room()` in Postgres stops double-booking while the allocator re-plans live | 🏆 **1st, Voice & Video Agents track** |
| 3 Dec 2026 | **NS27 Arctic Express** · 200 on the day from 1,500+ · team of 4 | [`clawback`](https://github.com/ntizzy/clawback): Keenable fetches operators' new-customer prices, Claude extracts price and quote, code checks the quote word for word; CREEM checkout at 20% of the proven gap | Top committer (139 commits) |
| 21 Nov 2026 | Hackathon build · Snowflake | [`kinetic-ring`](https://github.com/ntizzy/kinetic-ring): MediaPipe pose in a Web Worker classifies punches live in three.js; events batched into Snowflake feed a Cortex coach card | Goalkeeper gameplay layer, seeded replay tests |
| 30 Nov 2026 | Corgi Cafe hack · theme *save time* | [`delay-repay-bot`](https://github.com/ntizzy/delay-repay-bot): regex parser for e-ticket emails; Delay Repay bands as pure functions shared by every screen | Built most of the app |

## ♦ Solver notes · G-Research trading game

Every round all teams see the same random reward. Taking it locks you out for 15 rounds, and if two teams take it, nobody gets paid. Fold or call, every round. Code, simulator and benchmark: [`gresearch-trading-game`](https://github.com/ntizzy/gresearch-trading-game).

```text
call X  iff  X > d[n] = V[n-1] - V[n-16]        # pot odds: the rounds a lockout costs
V[n]        = V[n-1] + E[(X - d[n])+]            # one-pass DP; threshold falls as the game ends
value(X)    = X · P(no free opponent claims X)   # reads taken from public lock changes
```

- Opponent reads from public state only: free at t-2 and locked at t-1 means they claimed, giving each opponent's P(claim | reward)
- DP refitted on collision-adjusted values, with a claim-rate damper when claims keep colliding
- Own simulator of the collision rule: **1st in 29 of 30** simulated 24-team games against cutoff bots

## ♣ Cash games · experience

| Room | Seat | Dates | Biggest pot |
|---|---|---|---|
| **Queen's Tower Capital** | Quant trader/researcher · 1 of 8 first-years (<5% acceptance) | Oct 2026 – now | **+13.7% in 13 days**, top P&L of 8 |
| **NewDay** | AI · ML · data engineering intern | Mar – Sep 2026 | LightGBM credit-risk model scoring **6k+** accounts daily; RAG assistant evaluated on **6** metrics; SQL reconciliation across **2,000+** tables |
| **A\* AI** | Lead AI developer · Sterling VC-backed | Dec 2025 – Jun 2026 | Led **15** people; **10k+** users, **1k+** paid subscriptions, **£5k+ MRR** |

## 🂡 Other tables · repos

| Repo | What it is |
|---|---|
| [`gresearch-trading-game`](https://github.com/ntizzy/gresearch-trading-game) | My G-Research strategy, simulator and benchmark |
| [`aftershock`](https://github.com/ntizzy/aftershock) · [`clawback`](https://github.com/ntizzy/clawback) · [`kinetic-ring`](https://github.com/ntizzy/kinetic-ring) · [`delay-repay-bot`](https://github.com/ntizzy/delay-repay-bot) | Team hackathon builds, forked with my part written up in each README |
| [My commits to `rohansharmacode/motion-boxing`](https://github.com/rohansharmacode/motion-boxing/commits?author=ntizzy) | UI kit, API client and game integration, merged into the team repo by pull request |

## 🪙 Chip rack · stack

<img src="https://skillicons.dev/icons?i=python,ts,js,react,nextjs,postgres,supabase,aws,docker,githubactions,threejs,haskell,matlab&theme=dark" alt="Python, TypeScript, JavaScript, React, Next.js, Postgres, Supabase, AWS, Docker, GitHub Actions, three.js, Haskell, MATLAB" />

`Snowflake` `Airflow` `LightGBM` `NumPy` `pandas` `FastAPI` `LangChain` `pytest` `Streamlit` `SageMaker` `Bedrock` `AWS CDK`

## 🎴 Next hand · right now

<img src="assets/nexthand.svg" width="100%" alt="Next hand. Pre-flop, building: systematic strategies at Queen's Tower Capital; backtesting tools for the QTC desk; hackathon builds, voice agents and LLM tools. Reads, ask me about: optimal stopping and lockout DPs (G-Research); O(1) poker hand evaluators (final table); shipping ML to production (SageMaker, Snowflake); RAG evals (answer correctness, F1). Off the felt: Zetamac 80, cricket 1st XI, football 1st XI, poker at Imperial PokerSoc; also swimming, surfing, mango farming." />

<div align="center">

<img src="https://streak-stats.demolab.com?user=ntizzy&theme=dark&hide_border=true&background=0B2A1F&ring=D9B45A&fire=D6334A&currStreakLabel=D9B45A&sideLabels=F1E9D6&currStreakNum=F1E9D6&sideNums=F1E9D6&dates=93AD9F" alt="GitHub contribution streak" />

`GG · SEE YOU AT THE NEXT TABLE ♠♥♦♣`

</div>
