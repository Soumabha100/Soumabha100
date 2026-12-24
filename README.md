<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" width="100%" alt="Soumabha Majumder — Backend-focused full-stack developer in Kolkata building with Java, Spring Boot, React, TypeScript, and Applied AI">
</picture>

<br>

<p>
  <a href="https://www.linkedin.com/in/soumabha100/"><img src="https://img.shields.io/badge/LinkedIn-121A2B?style=for-the-badge&logo=linkedin&logoColor=4F9CF9" alt="LinkedIn"></a>
  <a href="mailto:soumabhamajumder@gmail.com"><img src="https://img.shields.io/badge/Email-121A2B?style=for-the-badge&logo=gmail&logoColor=F59E0B" alt="Email"></a>
  <a href="https://leetcode.com/u/Soumabha100/"><img src="https://img.shields.io/badge/LeetCode-121A2B?style=for-the-badge&logo=leetcode&logoColor=F59E0B" alt="LeetCode"></a>
  <a href="https://x.com/soumabha100"><img src="https://img.shields.io/badge/X-121A2B?style=for-the-badge&logo=x&logoColor=E8EEF9" alt="X"></a>
  <img src="https://komarev.com/ghpvc/?username=Soumabha100&style=for-the-badge&color=6DB33F&label=VIEWS" alt="Profile Views">
</p>

<p>
  <a href="#-01--about--snapshot"><b>About</b></a> ·
  <a href="#-02--featured-work"><b>Work</b></a> ·
  <a href="#-03--verified-toolbox"><b>Toolbox</b></a> ·
  <a href="#-04--leetcode--dsa"><b>LeetCode</b></a> ·
  <a href="#-05--experience-credentials--hackathons"><b>Credentials</b></a> ·
  <a href="#-06--github-telemetry--contribution-trail"><b>Telemetry</b></a> ·
  <a href="#-07--lets-connect"><b>Connect</b></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/wave-dark.gif">
  <img src="./assets/wave-light.gif" width="100%" alt="">
</picture>

</div>

## ◈ 01 / ABOUT & SNAPSHOT

<img src="https://github.com/Soumabha100.png?size=240" align="right" width="118" alt="Soumabha Majumder">

I'm a B.Tech Computer Science undergraduate at **Swami Vivekananda Institute of Science & Technology** (`2024 – 2028`) who enjoys the part of software you don't see first: **REST APIs, authentication, database schemas, and clean service boundaries.** I build the frontend too, so I can take a feature end-to-end from PostgreSQL or MongoDB to React.

Across my projects I work across **three backend ecosystems** (`Java + Spring Boot`, `Node.js + Express`, and `Python + FastAPI`) and ship modern **React / TypeScript** interfaces — alongside applied AI workflows like multi-LLM comparison and RAG document intelligence.

> **Build philosophy:** Solve a real problem. Keep boundaries clean. Ship honestly — separate what works end-to-end from what's still a prototype.

<br clear="right">

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.gif">
  <img src="./assets/terminal-light.gif" width="96%" alt="Animated terminal snapshot of Soumabha Majumder's verified developer profile">
</picture>
</div>

<br>

<table>
<tr>
<td width="50%" valign="top">

### `FOCUS.exe`

- **Backend engineering** with Java & Spring Boot (NPTEL **90%**, IIT Kharagpur)
- **Full-stack delivery** with React 19, TypeScript & Tailwind CSS
- **Authentication & data modeling** (JWT HttpOnly cookies, RBAC, PostgreSQL, Flyway)
- **DSA in Java** — building daily fundamentals via LeetCode & `Java-DSA`
- **Applied AI** — multi-LLM orchestration & RAG pipelines

</td>
<td width="50%" valign="top">

### `NOW_BUILDING.log`

- 🚌 **One Go Bus** — West Bengal bus booking platform with Spring Boot 4.1 + React 19
- 🏛️ **Samvad Setu** — SIH 2026 civic innovation portal (*Team Lead, Team Phoenix*)
- 🧠 **Second Brain** — RAG multi-document chat (*Primary Frontend Designer*)
- 🧩 **LeetCode Streak** — consistent Java problem solving (`90.91%` acceptance)
- ☁️ **Deepening next** — Redis, AWS fundamentals & Spring AI

</td>
</tr>
</table>

---

## ◈ 02 / FEATURED WORK

### 🚌 One Go Bus · *Flagship · Actively Developed*
**AI-assisted bus search and seat booking platform for West Bengal.** Built with [tamalika2006](https://github.com/tamalika2006) as a Spring Boot 4.1 + React 19 monorepo with a Flyway-migrated PostgreSQL catalog of **15 operators · 360 stops · 236 routes · 698 route-stop records**.

`React 19` `TypeScript` `Tailwind CSS` `Java` `Spring Boot 4.1` `PostgreSQL` `Flyway` `JWT (HttpOnly)`

**[Explore repository →](https://github.com/Soumabha100/Smart-Bus-App)**

<details>
<summary><b>Architecture & honest implementation status</b> (click to expand)</summary>
<br>

```mermaid
flowchart LR
    UI["React 19 + TS"] -->|REST + HttpOnly JWT| C["Controller"]
    C --> S["Service Layer"]
    S --> R["JPA Repository"]
    R --> DB[("PostgreSQL + Flyway")]
    S -.->|planned locks| K[("Redis")]
    S -.->|planned AI| AI["Spring AI / Gemini"]
```

| Capability | Status |
|:--|:--|
| Auth, OTP endpoints & HttpOnly JWT cookies | ✅ Working end-to-end |
| Traveler profile, preferences & saved travelers (up to 6) | ✅ Working end-to-end |
| Bus catalog, paginated routes & stop timeline API | ✅ Working end-to-end |
| Health & DB latency monitoring | ✅ Working end-to-end |
| Search filters, deck seat picker & AI chat UI | 🚧 UI / in-memory prototype |
| Redis seat locks, payments & Spring AI / pgvector | 🗺️ Planned |

*My primary contribution focuses on frontend design & implementation, admin database management, route discovery, profile, booking, and ticket experiences.*

</details>

<br>

<table>
<tr>
<td width="50%" valign="top">

### 🏛️ Samvad Setu
**SIH 2026 Internal Round Cleared · Team Lead**

Civic innovation portal for **Govt. of Jharkhand (`PS ID26043`)** connecting citizens, municipalities, universities, and CSR sponsors. Built with **Team Phoenix** (web app + Android beta).

`TypeScript` `React` `Node.js` `Express` `MongoDB` `JWT` `RBAC`

**[Source](https://github.com/Team-Phoenix-100/Samvad-Setu)** · **[Android Beta v1.0.0](https://github.com/Team-Phoenix-100/Samvad-Setu/releases/tag/1.0.0)** · **[Live Demo](https://lnkd.in/gykpWG_S)**

</td>
<td width="50%" valign="top">

### 🎓 IntelliClass
**SIH 2025 Rank #13 · Pitched at GES 2026 (IIT KGP)**

Multi-role smart classroom ecosystem for students, teachers, parents, and admins featuring QR-based attendance, analytics, and personalized learning paths (*Team Lead, NextGen Coders*).

`React` `React Native` `Node.js` `Express` `MongoDB` `JWT` `Docker`

**[Source](https://github.com/Soumabha100/Smart-Classroom)** · **[Presentation](https://lnkd.in/gnDKT4V4)**

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🤖 Multi-LLM Chat
**Parallel AI Response Comparator**

Send a single prompt to multiple LLM providers asynchronously, compare answers side-by-side, and continue conversations with a chosen model in a responsive glassmorphism UI.

`React 19` `Vite` `Tailwind CSS` `Python` `FastAPI` `asyncio` `Firebase`

**[Source →](https://github.com/Soumabha100/multi-llm)**

</td>
<td width="50%" valign="top">

### 🐦 X-Clone
**ExcelR MERN Internship · Most-Starred Repo (7★)**

Full-stack social app with decoupled frontend/backend architecture, password hashing, cookie-based JWT auth, and cloud media uploads via Cloudinary & Multer.

`React` `Tailwind CSS` `Node.js` `Express` `MongoDB` `Cloudinary` `JWT`

**[Source](https://github.com/Soumabha100/X-clone)** · **[Backend](https://github.com/Soumabha100/X-clone-backend)** · **[Frontend](https://github.com/Soumabha100/X-clone-frontend)** · **[Live Demo](https://lnkd.in/gMiVzGKg)**

</td>
</tr>
</table>

<details>
<summary><b>More selected builds</b> (8 projects)</summary>
<br>

| Project | What it is | Role / Highlight | Stack |
|:--|:--|:--|:--|
| **Second Brain** · [Demo](https://lnkd.in/dUgfmVCa) | RAG multi-document AI chat with citations (PDF, docs, images) | Primary Frontend Designer | React, FastAPI, MongoDB, Gemini, RAG |
| [**Employee Leave Management**](https://github.com/Soumabha100/Employee-Leave-Management-System) | Attendance, leave approvals & role-based balances | Architecture, auth & profile | Node.js, Express, MongoDB, JWT |
| [**Hospital Management System**](https://github.com/Soumabha100/Hospital-Management-System-Java) | Core Java management app with JSON persistence | Solo build | Java |
| [**Face Detection Model**](https://github.com/Soumabha100/face-detection-model) | Computer-vision face analysis app (`2★`) | ML exploration | Python, OpenCV, DeepFace, TensorFlow, Streamlit |
| [**Space Biology Engine**](https://github.com/Soumabha100/Space-Biology-Engine) | Research-oriented computational tool (`2★`) | Prototype build | TypeScript |
| [**Travia Booking App**](https://github.com/Soumabha100/Travia-Online-Booking-Application) | Travel & online booking application (`1★`) | Full-stack build | JavaScript |
| [**NovaFlow SaaS**](https://github.com/Soumabha100/NovaFlow-SaaS-App) · [Demo](https://lnkd.in/ggSge3e7) | Client-based SaaS landing page | Frontend delivery | React, Vite, Tailwind CSS |
| [**Java DSA**](https://github.com/Soumabha100/Java-DSA) | Ongoing data structures & algorithms practice (`1★`) | Daily problem solving | Java |

</details>

---

## ◈ 03 / VERIFIED TOOLBOX

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg">
  <img src="./assets/stack-light.svg" width="100%" alt="Verified tech stack: Java, Spring Boot, Node.js, Express.js, REST APIs, JWT + RBAC, Python, FastAPI, React, TypeScript, JavaScript, Tailwind CSS, Vite, React Native, PostgreSQL, MongoDB, Firestore, Flyway, Gemini API, Multi-LLM, RAG, Embeddings, OpenCV, Git, GitHub, Docker, Postman, Maven, Cloudinary, Render, Vercel">
</picture>
</div>

<sub>Only technologies evidenced across my repositories, shipped projects, and verified certifications are listed as solid pills. Dashed pills represent what I am actively deepening next — never inflated as production mastery.</sub>

---

## ◈ 04 / LEETCODE & DSA

<!--
  Live auto-updating card (zero manual edits required):
  - Default below uses leetcard.jacoblin.cool (live instantly with 52-week heatmap).
  - Once you push .github/workflows/leetcode.yml and let it run once, you can switch to
    your self-hosted exact-palette SVG (includes acceptance ring, active days, streak,
    Java count & DSA topic tags, auto-refreshed every ~15 min):
      dark:  https://raw.githubusercontent.com/Soumabha100/Soumabha100/leetcode-output/leetcode-dark.svg
      light: https://raw.githubusercontent.com/Soumabha100/Soumabha100/leetcode-output/leetcode-light.svg
-->

<div align="center">
<a href="https://leetcode.com/u/Soumabha100/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://leetcard.jacoblin.cool/Soumabha100?theme=dark&font=JetBrains+Mono&ext=heatmap&border=0&radius=16">
  <img src="https://leetcard.jacoblin.cool/Soumabha100?theme=light&font=JetBrains+Mono&ext=heatmap&border=0&radius=16" width="76%" alt="Live LeetCode stats and 52-week heatmap for Soumabha100">
</picture>
</a>
</div>

<br>

<sub><b>Live auto-update enabled</b> via LeetCode card &amp; <a href="./.github/workflows/leetcode.yml"><code>leetcode.yml</code></a> (15-min schedule). Primary language: <b>Java</b> · Level: <b>Foundation Building</b> alongside <a href="https://github.com/Soumabha100/Java-DSA"><code>Java-DSA</code></a>.</sub>

<details>
<summary><b>Verified DSA topic tags &amp; streak summary</b> (snapshot: Dec 24, 2026)</summary>
<br>

| Metric | Value |
|:--|:--|
| **Profile** | [`leetcode.com/u/Soumabha100`](https://leetcode.com/u/Soumabha100/) |
| **Acceptance Rate** | **90.91%** (`11` submissions · `10` accepted) |
| **Streaks & Activity** | `4` active days · `2`-day all-time max streak *(active Dec 2026)* |
| **Primary Language** | **Java** (`10 / 10` problems solved) |

**Topic Tags:**
- **Fundamental:** `Array ×9` · `Two Pointers ×3` · `Sorting ×2` · `Stack ×1`
- **Intermediate:** `Hash Table ×2` · `Math ×2` · `Recursion ×1`
- **Advanced:** `Dynamic Programming ×4` · `Divide & Conquer ×2` · `Monotonic Stack ×1`

**Recent AC:** `Squares of a Sorted Array` · `Majority Element` · `Running Sum of 1d Array` · `Move Zeroes` · `Plus One` · `Fibonacci Number` · `Two Sum`

</details>

---

## ◈ 05 / EXPERIENCE, CREDENTIALS & HACKATHONS

<table>
<tr>
<th align="left">When</th>
<th align="left">Role / Milestone</th>
<th align="left">Organization & Verified Highlight</th>
</tr>
<tr>
<td><b>Jul 2025</b> · 1 mo</td>
<td>Full Stack Web Developer Intern (MERN)</td>
<td><b>ExcelR</b> — Built & deployed live project <code>X-Clone</code> (JWT, MongoDB, Cloudinary)</td>
</tr>
<tr>
<td><b>2024 – 2028</b></td>
<td>B.Tech, Computer Science & Engineering</td>
<td><b>Swami Vivekananda Institute of Science & Technology</b> (MAKAUT) · Coding Club, Hackathons</td>
</tr>
</table>

### Verified Certifications

| Certification | Issuer | Issued | Highlight / Credential ID |
|:--|:--|:--|:--|
| **Programming in Java & OOPs** | **NPTEL (IIT Kharagpur)** | May 2026 | **90% consolidated score** · `NPTEL26CS36S858702725` |
| **Digital Productivity with AI** | **UNICEF** | Jan 2026 | `2576265_37_rq5m0` |
| **Full Stack Development — MERN** | **ExcelR** | Aug 2025 | `AIV - F79014/ ExcelR` |

### Hackathons & Recognition
- **Smart India Hackathon (SIH) 2026** — Cleared Internal Round (*Team Lead, Team Phoenix* · SVIST 241 · `PS ID26043`, Govt. of Jharkhand)
- **GES 2026 @ IIT Kharagpur** — Pitched **IntelliClass** to investors (Jan 30 – Feb 1, 2026)
- **Smart India Hackathon (SIH) 2025** — **Rank #13** Internal Hackathon (*Team Lead, NextGen Coders* · Selected for Online Round)
- **IIITB COMET 2026** — Participant

---

## ◈ 06 / GITHUB TELEMETRY & CONTRIBUTION TRAIL

<div align="center">

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Soumabha100&show_icons=true&hide_border=true&bg_color=0B0F19&title_color=4F9CF9&text_color=E8EEF9&icon_color=6DB33F&rank_icon=github">
    <img height="175" src="https://github-readme-stats.vercel.app/api?username=Soumabha100&show_icons=true&hide_border=true&bg_color=F8FAFC&title_color=1D63D8&text_color=0F172A&icon_color=3F7D1F&rank_icon=github" alt="Soumabha100 GitHub stats">
  </picture>
  &nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Soumabha100&layout=compact&hide_border=true&bg_color=0B0F19&title_color=4F9CF9&text_color=E8EEF9">
    <img height="175" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Soumabha100&layout=compact&hide_border=true&bg_color=F8FAFC&title_color=1D63D8&text_color=0F172A" alt="Top languages for Soumabha100">
  </picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=Soumabha100&hide_border=true&background=0B0F19&ring=6DB33F&fire=F59E0B&currStreakNum=E8EEF9&sideNums=E8EEF9&currStreakLabel=4F9CF9&sideLabels=93A4C3&dates=667A9A">
  <img width="62%" src="https://streak-stats.demolab.com?user=Soumabha100&hide_border=true&background=F8FAFC&ring=3F7D1F&fire=B45309&currStreakNum=0F172A&sideNums=0F172A&currStreakLabel=1D63D8&sideLabels=52627A&dates=64748B" alt="Soumabha100 GitHub streak stats">
</picture>

<br>

<sub><b>Verified Snapshot (Dec 24, 2026):</b> 28 public repositories · 26 stars received · 294 contributions in the last year · Pull Shark ×2 · YOLO · Org: <a href="https://github.com/Team-Phoenix-100">Team-Phoenix-100</a></sub>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Soumabha100/Soumabha100/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Soumabha100/Soumabha100/output/snake.svg" width="100%" alt="Animated snake eating Soumabha100's GitHub contributions">
</picture>

</div>

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/wave-dark.gif">
  <img src="./assets/wave-light.gif" width="100%" alt="">
</picture>

## ◈ 07 / LET'S CONNECT

Building something with **Java, Spring Boot, React, or Applied AI**? I'm always open to collaborating, hackathons, and **backend / full-stack internship opportunities from 2027**.

<p>
  <a href="mailto:soumabhamajumder@gmail.com"><img src="https://img.shields.io/badge/soumabhamajumder%40gmail.com-121A2B?style=for-the-badge&logo=gmail&logoColor=F59E0B" alt="Email Soumabha"></a>
  <a href="https://www.linkedin.com/in/soumabha100/"><img src="https://img.shields.io/badge/in%2Fsoumabha100-121A2B?style=for-the-badge&logo=linkedin&logoColor=4F9CF9" alt="LinkedIn Soumabha"></a>
  <a href="https://leetcode.com/u/Soumabha100/"><img src="https://img.shields.io/badge/LeetCode-Soumabha100-121A2B?style=for-the-badge&logo=leetcode&logoColor=F59E0B" alt="LeetCode Soumabha"></a>
  <a href="https://github.com/Soumabha100?tab=repositories"><img src="https://img.shields.io/badge/All%20Repositories-121A2B?style=for-the-badge&logo=github&logoColor=E8EEF9" alt="All Repositories"></a>
</p>

<sub>Engineered for both dark & light themes · Built with verified facts & zero broken widgets · Kolkata, India</sub>

</div>
