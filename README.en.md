<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Rodrigo Guimarães Oliveira, Software Engineering student at FIAP. Python back-end and applied AI: APIs, LLMs and automation.">
</picture>

<p align="center">
  <strong>Python back-end and applied AI</strong> · APIs, LLMs and automation<br>
  <strong>Rodrigo Guimarães Oliveira</strong> · Software Engineering student at FIAP · Uberlândia, Brazil<br>
  <a href="https://rgoliveira-dev.github.io/">Portfolio</a> · <a href="https://www.linkedin.com/in/rodrigo-guimar%C3%A3es-oliveira-a923b8412/">LinkedIn</a> · <a href="mailto:rgoliveira.dev@gmail.com">Email</a><br>
  <sub><a href="README.md">Português</a> · English</sub>
</p>

## About

I am a business owner moving into software. I am in my first year of Software Engineering at FIAP, focusing on **Python back-end** and **applied AI**: APIs, automation and integrating language models (LLMs) with business rules.

Running my own business taught me product thinking: finding where operations lose time and money, prioritizing what solves the problem and owning what gets delivered. That is why each of my projects starts from a concrete problem, not from a tool.

Every repository documents my decisions and what broke along the way, in a *Decisões e aprendizados* section. I use AI as a tutor and coding assistant, and I say so openly. Twenty-nine years of jiu-jitsu shaped how I study: repetition, correction and no skipped steps.

## Where I am now

- **Education:** Software Engineering at FIAP (São Paulo, online), since August 2026.
- **Built so far:** a REST API with FastAPI, Pydantic and SQLite; Python automation and API integration scripts; a group web prototype published on GitHub Pages.
- **Next study cycle:** automated tests, PostgreSQL, Docker, authentication and deployment; then LLM integration and RAG in Python back-ends.
- **Problems I care about:** automating small-business routines, organizing financial data, study tools and public-safety services.

## Technologies

**Used in my repositories**<br>
<sub>Each one appears in at least one of my public projects.</sub>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/python-dark.svg"><img src="assets/stack/python-light.svg" alt="Python" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/fastapi-dark.svg"><img src="assets/stack/fastapi-light.svg" alt="FastAPI" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/pydantic-dark.svg"><img src="assets/stack/pydantic-light.svg" alt="Pydantic" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/sqlite-dark.svg"><img src="assets/stack/sqlite-light.svg" alt="SQLite" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/html5-dark.svg"><img src="assets/stack/html5-light.svg" alt="HTML" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/css-dark.svg"><img src="assets/stack/css-light.svg" alt="CSS" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/javascript-dark.svg"><img src="assets/stack/javascript-light.svg" alt="JavaScript" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/git-dark.svg"><img src="assets/stack/git-light.svg" alt="Git" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/github-dark.svg"><img src="assets/stack/github-light.svg" alt="GitHub Pages" width="84" height="72"></picture>
</p>

<sub>Python · FastAPI · Pydantic · SQLite and SQL · HTML · CSS · JavaScript · Git · GitHub Pages</sub>

**Learning**<br>
<sub>Present in my ongoing projects. I am still learning them.</sub>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/typescript-dark.svg"><img src="assets/stack/typescript-light.svg" alt="TypeScript" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/react-dark.svg"><img src="assets/stack/react-light.svg" alt="React" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/nodedotjs-dark.svg"><img src="assets/stack/nodedotjs-light.svg" alt="Node.js" width="84" height="72"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack/googlegemini-dark.svg"><img src="assets/stack/googlegemini-light.svg" alt="Gemini API" width="84" height="72"></picture>
</p>

<sub>TypeScript · React · Node.js · Gemini API · Playwright</sub>

**Next** · PostgreSQL, Docker, pytest, authentication and deployment.

## Selected projects

### [AquaAlert](https://github.com/rgoliveira-dev/aquaalert)
`Group, academic` `FIAP Global Solution 2026`

**Problem.** Flood and landslide alerts are usually generic: they do not say where to go, do not confirm whether people are safe and do not help those who cannot leave home alone.<br>
**Solution.** A two-sided prototype: a resident app (alert with instructions, route to the nearest shelter, help request and risk reports) and a Civil Defense dashboard. Each neighborhood's level comes from a simple rule combining forecast rain, local risk and confirmed reports; the shelter route avoids river blocks.<br>
**Stack.** Plain HTML, CSS and JavaScript, no libraries, with accessibility features (keyboard navigation, high contrast, alert read aloud).<br>
**My role.** Technical lead of the CoreForge team (5 members), responsible for the app simulator and for integrating the pages.<br>
**Links.** [Repository](https://github.com/rgoliveira-dev/aquaalert) · [Live site](https://rgoliveira-dev.github.io/aquaalert/) · [Pitch video](https://www.youtube.com/watch?v=-1qhXfkg5fI)

### [Investment Report API](https://github.com/rgoliveira-dev/api-relatorio-investimentos)
`Study project` `Individual`

**Problem.** Tracking a portfolio means recording each position and consolidating results by asset type.<br>
**Solution.** REST API with CRUD for investments and a `/relatorio` endpoint that aggregates by asset type and computes portfolio profit and return. Data is stored in SQLite.<br>
**Stack.** Python, FastAPI, Pydantic, SQLite.<br>
**My role.** Built it end to end; the repository documents endpoints, architecture and decisions. No automated tests or deployment yet.<br>
**Links.** [Repository](https://github.com/rgoliveira-dev/api-relatorio-investimentos)

### [StudyRound](https://github.com/rgoliveira-dev/StudyRound)
`Personal project` `MVP in progress`

**Problem.** Self-learners struggle to turn large subjects into daily goals and keep a steady pace.<br>
**Solution.** Web app that ties each goal to Pomodoro sessions, tracks progress with XP, streaks and badges, and offers an AI tutor by text and voice.<br>
**Stack.** TypeScript, React, Vite, Tailwind CSS, Express, Gemini API.<br>
**My role.** Product concept, gamification rules and documentation. The app scaffold was created with Google AI Studio. Data is still stored only in the browser.<br>
**Links.** [Repository](https://github.com/rgoliveira-dev/StudyRound)

### [PDF Collector for NotebookLM](https://github.com/rgoliveira-dev/coletor-pdfs-notebooklm)
`Personal tool` `Automation`

**Problem.** NotebookLM cannot import pages protected by bot checks or rendered with JavaScript.<br>
**Solution.** A script that opens a visible Chrome window, pauses for the user to solve checks manually, extracts the real text and creates one searchable PDF per page, plus a JSON report. It does not bypass any protection.<br>
**Stack.** Node.js, Playwright.<br>
**My role.** Individual project, from scope to setup docs for macOS and Windows.<br>
**Links.** [Repository](https://github.com/rgoliveira-dev/coletor-pdfs-notebooklm)

<details>
<summary><strong>Other study projects</strong></summary>
<br>

- [`integrador-apis-cripto-cambio`](https://github.com/rgoliveira-dev/integrador-apis-cripto-cambio) · cross-checks two public APIs to validate the Bitcoin price in BRL. Python and requests.
- [`banco-investimentos-sqlite`](https://github.com/rgoliveira-dev/banco-investimentos-sqlite) · relational modeling, JOINs and aggregations over a portfolio. Python and SQLite.
- [`relatorio-automatico`](https://github.com/rgoliveira-dev/relatorio-automatico) · reads an investments CSV and writes a return report. Python.
- [`organizador-arquivos`](https://github.com/rgoliveira-dev/organizador-arquivos) · sorts files by type, safe to run repeatedly. Python.
- [`agenda-contatos-cli`](https://github.com/rgoliveira-dev/agenda-contatos-cli) · command-line contact book with input validation. Python.
- [`gerenciador-tarefas-cli`](https://github.com/rgoliveira-dev/gerenciador-tarefas-cli) · command-line task manager with OOP. Python.
- [`cotacao-cripto`](https://github.com/rgoliveira-dev/cotacao-cripto) · page that consumes the CoinGecko API. HTML, CSS and JavaScript.
- [`rgoliveira-dev.github.io`](https://github.com/rgoliveira-dev/rgoliveira-dev.github.io) · my portfolio, live at [rgoliveira-dev.github.io](https://rgoliveira-dev.github.io/) (Portuguese). HTML, Tailwind CSS and JavaScript.

</details>

## Recent activity

Most recently updated public repositories. A workflow in this repository refreshes the list every week; GitHub's contribution graph is further down this page.

<!-- ATIVIDADE:INICIO -->
- [`coletor-pdfs-notebooklm`](https://github.com/rgoliveira-dev/coletor-pdfs-notebooklm) · JavaScript · updated Dec 2, 2026
- [`rgoliveira-dev.github.io`](https://github.com/rgoliveira-dev/rgoliveira-dev.github.io) · HTML · updated Dec 2, 2026
- [`agenda-contatos-cli`](https://github.com/rgoliveira-dev/agenda-contatos-cli) · Python · updated Dec 2, 2026
- [`StudyRound`](https://github.com/rgoliveira-dev/StudyRound) · TypeScript · updated Dec 2, 2026
- [`aquaalert`](https://github.com/rgoliveira-dev/aquaalert) · JavaScript · updated Dec 2, 2026

<sub>Generated from the public GitHub API on Dec 2, 2026.</sub>
<!-- ATIVIDADE:FIM -->

## Contact

Open to talking about entry-level Python back-end roles and teams building AI-powered products.

**Portfolio:** [rgoliveira-dev.github.io](https://rgoliveira-dev.github.io/)

**LinkedIn:** [Rodrigo Guimarães Oliveira](https://www.linkedin.com/in/rodrigo-guimar%C3%A3es-oliveira-a923b8412/)

**Email:** [rgoliveira.dev@gmail.com](mailto:rgoliveira.dev@gmail.com)
