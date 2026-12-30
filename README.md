![SOVIETGEEK in sculpted metal beside an isometric stack of blue and mint computer chips](assets/hero.svg)

# Utkarsh Yadav

**Java Backend Developer · AI Engineering · B.Tech CSE, Galgotias University · Class of 2027**

I build Spring Boot APIs and retrieval systems. My recent work focuses on two questions. How can a developer trace an AI answer back to its source? How can a dispatch service keep two simultaneous requests from claiming the same ambulance?

**Open to Java backend and applied AI internships and graduate roles.**

[Email me](mailto:utkarshyadav9724@gmail.com) · [Portfolio](https://sovietgeek.github.io/My-Portfolio/) · [LinkedIn](https://www.linkedin.com/in/utkarshyadav/) · [Ask my AI assistant](https://sovietgeek.github.io/My-Portfolio/#ai-chat)

<!-- latest -->
**Latest project update** · [My-Portfolio](https://github.com/Sovietgeek/My-Portfolio/commit/906ca0047437f69ba2474a6a6c8bcbc26da2aba4) · 2026-12-30
<!-- latest -->

## Selected projects

<a href="https://github.com/Sovietgeek/Documind-AI"><img width="375" src="assets/project-0.svg" alt="DocuMind AI · Spring AI · Java 21 · Ollama"></a>

[DocuMind AI](https://github.com/Sovietgeek/Documind-AI) · [Walkthrough](https://documind-knowledge-desk.evergreenheron256.chatgpt.site/review.html)

I compare Spring MVC routes with Markdown guides across releases. For questions about code and PDFs, I combine keyword and vector search and cite the original lines or pages.

In a **40-question synthetic evaluation**, DocuMind flagged all 10 conflicting route pairs and declined all 10 questions with missing evidence. It answered 8 of 10 answerable questions. [Read the evaluation](https://github.com/Sovietgeek/Documind-AI/blob/main/docs/blueprint/M5-evaluation.md)

[![Build and tests](https://github.com/Sovietgeek/Documind-AI/actions/workflows/verify.yml/badge.svg)](https://github.com/Sovietgeek/Documind-AI/actions/workflows/verify.yml)

<details>
<summary>Watch the API review and explore the architecture</summary>

![DocuMind sample comparing three revisions of an API guide](assets/review.gif)

~~~mermaid
flowchart TD
  A[Java source and Markdown] --> B[Parse routes and compare paths]
  B --> C[Review changes by release]
  A --> D[Indexed passages]
  E[PDF pages] --> D
  D --> F[BM25 and cosine search]
  F --> G[Reciprocal rank fusion]
  G --> H[Answer with citations or decline]
~~~

</details>

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/Documind-AI)](https://github.com/Sovietgeek/Documind-AI/commits)

<a href="https://github.com/Sovietgeek/Emergency-dispatch-system"><img width="375" src="assets/project-1.svg" alt="Emergency 108 · Spring Boot · MySQL · JWT"></a>

[Emergency 108](https://github.com/Sovietgeek/Emergency-dispatch-system)

I use Haversine distance to rank eligible ambulances within the severity range. The service locks the selected row before assigning the vehicle, so a second dispatcher cannot claim it at the same time. [Concurrency design](https://github.com/Sovietgeek/Emergency-dispatch-system/blob/main/CONCURRENCY.md)

<details>
<summary>Dispatch sequence</summary>

~~~mermaid
sequenceDiagram
  Dispatcher->>API: Send location and severity
  API->>MySQL: Find eligible ambulances
  API->>API: Rank by distance
  API->>MySQL: Lock selected vehicle and check availability
  alt Available
    API->>MySQL: Save assignment and update status
    API-->>Dispatcher: Return assignment
  else Already taken
    API-->>Dispatcher: No duplicate assignment
  end
~~~

</details>

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/Emergency-dispatch-system)](https://github.com/Sovietgeek/Emergency-dispatch-system/commits)

<a href="https://github.com/Sovietgeek/Personal-Carbon-Calculator"><img width="375" src="assets/project-2.svg" alt="EcoVerse · Java · Spring Boot · PostgreSQL"></a>

[EcoVerse](https://github.com/Sovietgeek/Personal-Carbon-Calculator)

I built a Spring Boot and PostgreSQL app that groups daily emissions by transport, food and energy. Users can track how much of their carbon budget they have used.

[![EcoVerse build and tests](https://github.com/Sovietgeek/Personal-Carbon-Calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/Sovietgeek/Personal-Carbon-Calculator/actions/workflows/ci.yml)

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/Personal-Carbon-Calculator)](https://github.com/Sovietgeek/Personal-Carbon-Calculator/commits)

<details>
<summary>More projects · UPI Offline Mesh, Face and Glow, portfolio and algorithms</summary>

<a href="https://github.com/Sovietgeek/UPI_Without_Internet-main"><img width="375" src="assets/project-3.svg" alt="UPI Offline Mesh · Spring Boot · Mesh simulator"></a>

[UPI Offline Mesh](https://github.com/Sovietgeek/UPI_Without_Internet-main)

Simulates offline payment routing through a Bluetooth-style mesh and demonstrates deduplication on the backend.

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/UPI_Without_Internet-main)](https://github.com/Sovietgeek/UPI_Without_Internet-main/commits)

<a href="https://github.com/Sovietgeek/face-and-glow"><img width="375" src="assets/project-4.svg" alt="Face and Glow · Next.js · TypeScript · React"></a>

[Face and Glow](https://github.com/Sovietgeek/face-and-glow) · [Live site](https://v0-face-and-glow.vercel.app/)

A beauty parlour web app built with Next.js and TypeScript.

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/face-and-glow)](https://github.com/Sovietgeek/face-and-glow/commits)

<a href="https://github.com/Sovietgeek/My-Portfolio"><img width="375" src="assets/project-5.svg" alt="Portfolio · JavaScript · HTML · CSS"></a>

[Portfolio](https://github.com/Sovietgeek/My-Portfolio) · [Live site](https://sovietgeek.github.io/My-Portfolio/)

A desktop-inspired portfolio with draggable windows and an interactive terminal.

![Portfolio assistant, projects and terminal](assets/desktop.gif)

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/My-Portfolio)](https://github.com/Sovietgeek/My-Portfolio/commits)

<a href="https://github.com/Sovietgeek/DSA"><img width="375" src="assets/project-6.svg" alt="DSA · Java · Algorithms"></a>

[DSA](https://github.com/Sovietgeek/DSA)

Java solutions for data-structure and algorithm practice problems.

[![Latest commit](https://img.shields.io/github/last-commit/Sovietgeek/DSA)](https://github.com/Sovietgeek/DSA/commits)

</details>

## Experience and education

- **2023–2027 · Galgotias University** — B.Tech in Computer Science and Engineering.
- **Nov 2024–Jan 2025 · Infosys Springboard** — Java Full Stack Developer Intern. I developed sustainability features with Spring Boot and tested REST endpoints in Postman.
- **2025 · Oracle** — Oracle Cloud Infrastructure 2025 Certified Generative AI Professional.
- **2026 · DocuMind AI** — Built a versioned API review workflow and evaluated retrieval against conflicting documentation.

## Technical skills

**Java 21 · Spring Boot · Spring Security · JPA · MySQL · PostgreSQL · Spring AI · RAG · Docker**

<details>
<summary>Java backend and delivery</summary>

**Core Java**

<img src="assets/skills/coffee.svg" width="31" height="31" align="middle" alt=""> Java 17 & 21 &nbsp; <img src="assets/skills/boxes.svg" width="31" height="31" align="middle" alt=""> object-oriented design &nbsp; <img src="assets/skills/layers.svg" width="31" height="31" align="middle" alt=""> collections &nbsp; <img src="assets/skills/network.svg" width="31" height="31" align="middle" alt=""> data structures and algorithms

**APIs**

<img src="assets/skills/leaf.svg" width="31" height="31" align="middle" alt=""> Spring Boot &nbsp; <img src="assets/skills/workflow.svg" width="31" height="31" align="middle" alt=""> Spring MVC &nbsp; <img src="assets/skills/arrow-left-right.svg" width="31" height="31" align="middle" alt=""> REST &nbsp; <img src="assets/skills/list-checks.svg" width="31" height="31" align="middle" alt=""> request validation &nbsp; <img src="assets/skills/file-code-2.svg" width="31" height="31" align="middle" alt=""> OpenAPI &nbsp; <img src="assets/skills/book-open.svg" width="31" height="31" align="middle" alt=""> Swagger UI

**Security**

<img src="assets/skills/shield-check.svg" width="31" height="31" align="middle" alt=""> Spring Security &nbsp; <img src="assets/skills/key-round.svg" width="31" height="31" align="middle" alt=""> JWT authentication &nbsp; <img src="assets/skills/fingerprint.svg" width="31" height="31" align="middle" alt=""> access control

**Persistence**

<img src="assets/skills/database-zap.svg" width="31" height="31" align="middle" alt=""> Spring Data JPA &nbsp; <img src="assets/skills/cylinder.svg" width="31" height="31" align="middle" alt=""> MySQL &nbsp; <img src="assets/skills/database.svg" width="31" height="31" align="middle" alt=""> PostgreSQL &nbsp; <img src="assets/skills/hard-drive.svg" width="31" height="31" align="middle" alt=""> H2 &nbsp; <img src="assets/skills/git-branch.svg" width="31" height="31" align="middle" alt=""> Flyway migrations

**Reliability**

<img src="assets/skills/repeat-2.svg" width="31" height="31" align="middle" alt=""> Transactions &nbsp; <img src="assets/skills/lock-keyhole.svg" width="31" height="31" align="middle" alt=""> row-level locking &nbsp; <img src="assets/skills/copy-check.svg" width="31" height="31" align="middle" alt=""> idempotency &nbsp; <img src="assets/skills/timer.svg" width="31" height="31" align="middle" alt=""> background jobs &nbsp; <img src="assets/skills/activity.svg" width="31" height="31" align="middle" alt=""> Spring Boot Actuator

**Testing and delivery**

<img src="assets/skills/package.svg" width="31" height="31" align="middle" alt=""> Maven &nbsp; <img src="assets/skills/send.svg" width="31" height="31" align="middle" alt=""> Postman &nbsp; <img src="assets/skills/flask-conical.svg" width="31" height="31" align="middle" alt=""> Spring Boot tests &nbsp; <img src="assets/skills/git-fork.svg" width="31" height="31" align="middle" alt=""> Git &nbsp; <img src="assets/skills/play.svg" width="31" height="31" align="middle" alt=""> GitHub Actions &nbsp; <img src="assets/skills/container.svg" width="31" height="31" align="middle" alt=""> Docker Compose

</details>

<details>
<summary>AI engineering and retrieval</summary>

**Model integration**

<img src="assets/skills/brain.svg" width="31" height="31" align="middle" alt=""> Spring AI &nbsp; <img src="assets/skills/bot.svg" width="31" height="31" align="middle" alt=""> Ollama &nbsp; <img src="assets/skills/cpu.svg" width="31" height="31" align="middle" alt=""> Llama 3.2 &nbsp; <img src="assets/skills/sparkles.svg" width="31" height="31" align="middle" alt=""> OpenAI embeddings

**Document processing**

<img src="assets/skills/braces.svg" width="31" height="31" align="middle" alt=""> JavaParser &nbsp; <img src="assets/skills/file-text.svg" width="31" height="31" align="middle" alt=""> Apache PDFBox &nbsp; <img src="assets/skills/scissors.svg" width="31" height="31" align="middle" alt=""> text chunking &nbsp; <img src="assets/skills/tally-5.svg" width="31" height="31" align="middle" alt=""> token counting

**Retrieval-augmented generation (RAG)**

<img src="assets/skills/waypoints.svg" width="31" height="31" align="middle" alt=""> Vector embeddings &nbsp; <img src="assets/skills/target.svg" width="31" height="31" align="middle" alt=""> Qdrant &nbsp; <img src="assets/skills/triangle.svg" width="31" height="31" align="middle" alt=""> cosine similarity &nbsp; <img src="assets/skills/chart-no-axes-column.svg" width="31" height="31" align="middle" alt=""> BM25 &nbsp; <img src="assets/skills/combine.svg" width="31" height="31" align="middle" alt=""> reciprocal rank fusion

**Evaluation**

<img src="assets/skills/test-tubes.svg" width="31" height="31" align="middle" alt=""> Retrieval tests &nbsp; <img src="assets/skills/quote.svg" width="31" height="31" align="middle" alt=""> source citations &nbsp; <img src="assets/skills/split.svg" width="31" height="31" align="middle" alt=""> handling conflicting evidence &nbsp; <img src="assets/skills/circle-help.svg" width="31" height="31" align="middle" alt=""> handling unanswered questions

</details>

<details>
<summary>Frontend</summary>

<img src="assets/skills/js.svg" width="31" height="31" align="middle" alt=""> JavaScript &nbsp; <img src="assets/skills/ts.svg" width="31" height="31" align="middle" alt=""> TypeScript &nbsp; <img src="assets/skills/atom.svg" width="31" height="31" align="middle" alt=""> React &nbsp; <img src="assets/skills/next.svg" width="31" height="31" align="middle" alt=""> Next.js &nbsp; <img src="assets/skills/html.svg" width="31" height="31" align="middle" alt=""> HTML &nbsp; <img src="assets/skills/css.svg" width="31" height="31" align="middle" alt=""> CSS

</details>

## Developer activity

[![Public GitHub repositories, stars, yearly commits, contribution streaks and top languages](assets/stats.svg)](https://github.com/Sovietgeek?tab=repositories)

[![Utkarsh239 on LeetCode · solved problems by difficulty](assets/leetcode.svg)](https://leetcode.com/u/Utkarsh239/)

[![LeetCode submission heatmap](assets/submissions.svg)](https://leetcode.com/u/Utkarsh239/)

[![Animated 3D calendar of my GitHub contributions over the last 365 days](assets/calendar.svg)](https://github.com/Sovietgeek#js-contribution-activity)

![A pixel snake collecting my contribution blocks](assets/snake.svg)

[View activity](https://github.com/Sovietgeek#js-contribution-activity) · [Daily refresh history](https://github.com/Sovietgeek/Sovietgeek/actions/workflows/calendar.yml)

## Hire me

For Java backend or applied AI opportunities, [email utkarshyadav9724@gmail.com](mailto:utkarshyadav9724@gmail.com) or [connect on LinkedIn](https://www.linkedin.com/in/utkarshyadav/).

![Utkarsh Yadav · Java Developer, AI Engineer and Problem Solver](assets/terminal.svg)

<p align="center">
  <a href="https://github.com/Sovietgeek"><img width="21%" alt="GitHub" src="assets/github-link.svg"></a>
  <a href="https://www.linkedin.com/in/utkarshyadav/"><img width="21%" alt="LinkedIn" src="assets/linkedin-link.svg"></a>
  <a href="https://sovietgeek.github.io/My-Portfolio/"><img width="21%" alt="Portfolio" src="assets/portfolio-link.svg"></a>
  <a href="https://leetcode.com/u/Utkarsh239/"><img width="21%" alt="LeetCode" src="assets/leetcode-link.svg"></a>
</p>

<img src="assets/waves.svg" width="100%" alt="">
