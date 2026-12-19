<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&duration=2600&pause=900&color=0ECB81&center=true&vCenter=true&width=720&lines=%24+.%2Fnaman+--market-open;Quant+trader+%40+Queen's+Tower+Capital;1st+of+20+on+P%26L+%C2%B7+Millennium+%C3%97+AmplifyME;Computing+%40+Imperial+College+London" alt="$ ./naman --market-open · Quant trader @ Queen's Tower Capital · 1st of 20 on P&L, Millennium × AmplifyME · Computing @ Imperial College London" />

<a href="https://www.linkedin.com/in/naman-tiwari-906935326/"><img src="https://img.shields.io/badge/LinkedIn-Naman%20Tiwari-0b0e11?style=for-the-badge&logo=linkedin&logoColor=0ECB81&labelColor=161a1e" /></a>
<a href="https://github.com/ntizzy?tab=repositories"><img src="https://img.shields.io/badge/Repos-ntizzy-0b0e11?style=for-the-badge&logo=github&logoColor=EAECEF&labelColor=161a1e" /></a>

</div>

<img src="assets/ticker.svg" width="100%" alt="Results ticker: Millennium × AmplifyME 1st of 20 on P&L · G-Research Round 1 1st of 40 · QTC +13.7% in 13 days · Build Circuit 1st, Voice & Video Agents track · Poker bot final table of 200+ · A* AI 10k+ users · NS27 Arctic Express, picked from 1,500+" />

<img src="assets/quote.svg" width="100%" alt="NTWR · Naman Tiwari · London · Imperial · 2026–29. Role: quant trader/researcher at Queen's Tower Capital. Focus: systematic trading, production ML, agents. Education: BEng Computing, Imperial College London. Prior desks: NewDay (AI, ML and data engineering intern), A* AI (lead AI developer). Off-book: cricket and football 1st XI, surfing, poker. Key numbers: +13.7% in 13 days at QTC; 1st of 20 at Millennium × AmplifyME; 1st of 40 at G-Research; final table with my poker bot; 10k+ A* AI users." />

## 📈 Equity curve · career so far

<img src="assets/equity.svg" width="100%" alt="Equity curve of my career since December 2025, rising to an all-time high: 1. A* AI, lead AI developer of a 15-person team. 2. NewDay, data engineering intern. 3. NewDay, ML engineering intern, credit-risk model live. 4. NewDay, AI engineering intern, RAG evals. 5. Queen's Tower Capital, 1 of 8 first-years, +13.7% in 13 days. 6. G-Research 1st of 40 in Round 1, Millennium × AmplifyME 1st of 20 on P&L. 7. Build Circuit 26, 1st in the Voice & Video Agents track. 8. NS27 Arctic Express, picked from 1,500+ applicants." />

## 🧾 Trade blotter · hackathons and competitions

| Date | Venue | Fill · what I built | Result |
|---|---|---|---|
| Nov 2026 | **Millennium × AmplifyME** live trading sim · 20 teams picked from 500+ | Golden-cross trend-following; filtered false breakouts in sideways markets, cut size and tightened stops around macro news | 🟢 **1st of 20 on P&L** |
| Nov 2026 | **G-Research London Quant Challenge** · 40 teams from 2,000+ | Lockout DP for an optimal-stopping game, opponent-claim model from public state · [write-up below](#-research-desk--g-research-trading-game) | 🟢 **1st of 40, Round 1** |
| Nov 2026 | **Imperial AI Hackathon** poker bots · Jane Street & Optiver · 200+ teams | 8-max NLHE agent under a 10 ms limit: O(1) bitwise 7-card evaluator (49,205 rank keys, 8,192 flush masks), 2,000 Monte Carlo equity trials in <1 ms, Beta-Binomial opponent ranges | 🟢 **Final table** |
| 28 Nov 2026 | **Build Circuit 26** · Deen Developers, London · team of 3 | [`aftershock`](https://github.com/ntizzy/aftershock): ElevenLabs voice agents roll-call 340 residents in 133 households in 25 languages via tool calls to Supabase Edge Functions; an atomic `hold_room()` in Postgres stops double-booking while the allocator re-plans live | 🟢 **1st, Voice & Video Agents track** |
| 3 Dec 2026 | **NS27 Arctic Express** · 200 on the day from 1,500+ · team of 4 | [`clawback`](https://github.com/ntizzy/clawback): Keenable fetches operators' new-customer prices, Claude extracts price and quote, code checks the quote word for word; CREEM checkout at 20% of the proven gap | Top committer (139 commits) |
| 21 Nov 2026 | Hackathon build · Snowflake | [`kinetic-ring`](https://github.com/ntizzy/kinetic-ring): MediaPipe pose in a Web Worker classifies punches live in three.js; events batched into Snowflake feed a Cortex coach card | Goalkeeper gameplay layer, seeded replay tests |
| 30 Nov 2026 | Corgi Cafe hack · theme *save time* | [`delay-repay-bot`](https://github.com/ntizzy/delay-repay-bot): regex parser for e-ticket emails; Delay Repay bands as pure functions shared by every screen | Built most of the app |

## 📑 Research desk · G-Research trading game

Every round all teams see the same random reward. Taking it locks you out for 15 rounds, and if two teams take it, nobody gets paid. Code, simulator and benchmark: [`gresearch-trading-game`](https://github.com/ntizzy/gresearch-trading-game).

```text
accept X  iff  X > d[n] = V[n-1] - V[n-16]      # value of the rounds a lockout costs
V[n]          = V[n-1] + E[(X - d[n])+]          # one-pass DP; threshold falls as the game ends
value(X)      = X · P(no free opponent claims X) # opponents read from public lock changes
```

- Opponent models from public state only: free at t-2 and locked at t-1 means they claimed, giving each opponent's P(claim | reward)
- DP refitted on collision-adjusted values, with a claim-rate damper when claims keep colliding
- Own simulator of the collision rule: **1st in 29 of 30** simulated 24-team games against cutoff bots

## 🏦 Desk history · experience

| Desk | Seat | Dates | Best print |
|---|---|---|---|
| **Queen's Tower Capital** | Quant trader/researcher, market-taking arm · 1 of 8 first-years (<5% acceptance) | Oct 2026 – now | **+13.7% in 13 days**, top P&L of 8 |
| **NewDay** | AI · ML · data engineering intern | Mar – Sep 2026 | LightGBM credit-risk model scoring **6k+** accounts daily; RAG assistant evaluated on **6** metrics; SQL reconciliation across **2,000+** tables |
| **A\* AI** | Lead AI developer · Sterling VC-backed | Dec 2025 – Jun 2026 | Led **15** people; **10k+** users, **1k+** paid subscriptions, **£5k+ MRR** |

## 📂 Open positions · repos

| Repo | What it is |
|---|---|
| [`gresearch-trading-game`](https://github.com/ntizzy/gresearch-trading-game) | My G-Research strategy, simulator and benchmark |
| [`aftershock`](https://github.com/ntizzy/aftershock) · [`clawback`](https://github.com/ntizzy/clawback) · [`kinetic-ring`](https://github.com/ntizzy/kinetic-ring) · [`delay-repay-bot`](https://github.com/ntizzy/delay-repay-bot) | Team hackathon builds, forked with my part written up in each README |
| [My commits to `rohansharmacode/motion-boxing`](https://github.com/rohansharmacode/motion-boxing/commits?author=ntizzy) | UI kit, API client and game integration, merged into the team repo by pull request |

## 🛠️ Instruments · stack

<img src="https://skillicons.dev/icons?i=python,ts,js,react,nextjs,postgres,supabase,aws,docker,githubactions,threejs,haskell,matlab&theme=dark" alt="Python, TypeScript, JavaScript, React, Next.js, Postgres, Supabase, AWS, Docker, GitHub Actions, three.js, Haskell, MATLAB" />

`Snowflake` `Airflow` `LightGBM` `NumPy` `pandas` `FastAPI` `LangChain` `pytest` `Streamlit` `SageMaker` `Bedrock` `AWS CDK`

## 📊 Order book · right now

<img src="assets/orderbook.svg" width="100%" alt="Order book. Bids (building): systematic strategies, co-building at QTC; backtesting tools, net of costs; hackathon builds, voice agents and LLM tools. Asks (ask me about): optimal stopping and lockout DPs (G-Research); O(1) poker hand evaluators (final table); shipping ML to production (SageMaker, Snowflake); RAG evals (answer correctness, source F1). Off-exchange: Zetamac 80, cricket 1st XI, football 1st XI, poker at Imperial PokerSoc; also swimming, surfing, mango farming." />

<div align="center">

<img src="https://streak-stats.demolab.com?user=ntizzy&theme=dark&hide_border=true&background=0B0E11&ring=0ECB81&fire=F0B90B&currStreakLabel=0ECB81&sideLabels=EAECEF&currStreakNum=EAECEF&sideNums=EAECEF&dates=848E9C" alt="GitHub contribution streak" />

`MARKET CLOSED · POSITIONS FLAT · SEE YOU AT THE OPEN 🔔`

</div>
