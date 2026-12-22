<p align="center">
  <img src="./assets/hades-banner.gif" alt="HADES Systems Forge — animated cosmic banner" width="100%" />
</p>

<p align="center">
  <img src="./assets/boot-sequence.gif" alt="HADES boot sequence animation" width="82%" />
</p>

<h1 align="center">HADES <code>// SYSTEMS FORGE</code></h1>

<p align="center">
  <b>Build systems that listen. Create software that adapts.</b><br/>
  AI systems&nbsp; • &nbsp;Real-time software&nbsp; • &nbsp;Full-stack experiments
</p>

<p align="center">
  <a href="https://github.com/Hades-codes"><img src="https://img.shields.io/badge/GitHub-Hades--codes-15132b?style=for-the-badge&logo=github&logoColor=white" alt="GitHub profile" /></a>
  <a href="https://github.com/Hades-codes/Interruption-Recovery-from-scratch"><img src="https://img.shields.io/badge/FLAGSHIP-InterruptAI-7545c8?style=for-the-badge&logo=github&logoColor=white" alt="InterruptAI repository" /></a>
</p>

---

## `01 / ABOUT THE BUILDER`

I'm a developer interested in building useful, responsive software, with a current focus on AI-powered experiences and real-time interaction.

I enjoy taking a problem apart, understanding the system behind it, and turning the pieces into something people can actually use. This profile is my workshop: projects, experiments, and lessons from the build process.

## `02 / FEATURED BUILD — INTERRUPTAI`

<p align="center">
  <img src="./assets/interruptai-wave.gif" alt="Animated audio waveform for InterruptAI" width="100%" />
</p>

### 🎙️ InterruptAI — Real-time voice AI with interruption recovery

A voice agent built to handle **barge-in**, cancel outdated in-flight work, and continue with the user's latest instruction instead of returning stale results.

| SYSTEM CAPABILITY | WHAT IT DOES |
|:--|:--|
| **Instant interruption** | Stops active audio playback when the user speaks. |
| **Async task cancellation** | Cancels in-flight backend work when the request changes. |
| **Stale-result protection** | Uses generation IDs to discard results from outdated requests. |
| **Context recovery** | Preserves conversation context while following the new instruction. |

<p align="center">
  <a href="https://github.com/Hades-codes/Interruption-Recovery-from-scratch"><img src="https://img.shields.io/badge/EXPLORE_SOURCE-InterruptAI-8b5cf6?style=for-the-badge&logo=github&logoColor=white" alt="Explore InterruptAI source" /></a>
</p>

<details>
  <summary><b>View the system flow</b></summary>

  ```text
  USER VOICE
      │
      ▼
  SPEECH INPUT ───────► AI AGENT
                           │
                           ▼
                     TOOL / TASK LAYER
                           │
              USER INTERRUPTS THE REQUEST
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
       STOP AUDIO                 CANCEL OLD TASK
              │                         │
              └────────────┬────────────┘
                           ▼
                 FOLLOW THE NEW INTENT
                           │
                           ▼
                    RESPOND + RECOVER
  ```
</details>

## `03 / TECHNICAL ARSENAL`

<p align="center">
  <img src="https://img.shields.io/badge/Python-111827?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python" />
  <img src="https://img.shields.io/badge/AsyncIO-111827?style=for-the-badge&logo=python&logoColor=8B5CF6" alt="AsyncIO" />
  <img src="https://img.shields.io/badge/Voice%20AI-111827?style=for-the-badge&logo=openai&logoColor=white" alt="Voice AI" />
  <img src="https://img.shields.io/badge/REST%20APIs-111827?style=for-the-badge&logo=fastapi&logoColor=009688" alt="REST APIs" />
  <img src="https://img.shields.io/badge/Git-111827?style=for-the-badge&logo=git&logoColor=F05032" alt="Git" />
</p>

<!-- PROJECTS:START -->

## `PROJECTS / SELECTED BUILDS`

_Run `python scripts/update_projects.py` to populate this section from GitHub._

<!-- PROJECTS:END -->

## `04 / CURRENTLY IN THE LAB`

<p align="right">
  <img src="./assets/hades-radar.gif" alt="Animated HADES scanning radar" width="180" />
</p>

- Exploring better voice-first and AI-assisted experiences.
- Improving reliability around async workflows, cancellation, and recovery.
- Building practical full-stack projects and documenting what I learn.

## `05 / BUILD PHILOSOPHY`

> Make it useful. Make it understandable. Make it resilient. Then make it better.

---

<p align="center">
  <img src="./assets/hades-mark.svg" alt="HADES emblem" width="76" />
  <br/>
  <b>HADES // END OF TRANSMISSION</b>
  <br/>
  <sub>Thanks for visiting the forge. Explore a project, inspect the code, or say hello.</sub>
</p>
