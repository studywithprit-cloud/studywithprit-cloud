[![Prit Bhatt — Player 01. A blond character in a green winter parka stands beside a cat in falling snow. Press start to play Midnight Delivery.](./moonrise.svg?v=winter)](https://kozmik-lojik-github-io.vercel.app/#arcade)

<p align="center">
  <a href="https://kozmik-lojik-github-io.vercel.app/"><strong>Portfolio ↗</strong></a>　 /　 <a href="https://kozmik-lojik-github-io.vercel.app/projects.html">All 14 projects</a>　 /　 <a href="#quest-log">Quest log</a>　 /　 <a href="https://www.linkedin.com/in/prit-bhatt-25a892348">LinkedIn ↗</a>
</p>

## Hey, I’m Prit 🎮

Computer science student. Anime fan. The kind of player who takes the long way around the map just to see what’s there.

When I’m coding, I like figuring out what happens behind the screen. How does a game find the shortest path when the bridge is out? How do you get a language model to run when you’ve only got 512 MiB? I explored the first question in **OptiRoute** and turned it into a little browser game. The second became my **Résumé Match Explorer** experiment.

I build with **Python, TypeScript and React**, mostly around applied AI, computer vision and interactive web apps.

[![Midnight Delivery — play my three-map pathfinding game](./delivery.svg)](https://kozmik-lojik-github-io.vercel.app/#arcade)

## Quest log

| Stage | Pick a project | Your move |
| :---: | :--- | :--- |
| 01 | [**OptiRoute**](https://github.com/studywithprit-cloud/optiroute) | Close a street and watch A* and Dijkstra race to find a detour. |
| 02 | [**Guardian AI**](https://github.com/studywithprit-cloud/guardian-ai) | Try replaying a signed trade in the [contract tests](https://github.com/studywithprit-cloud/guardian-ai/blob/main/contracts/test/RiskRouter.test.js). See what stops it. |
| 03 | [**Résumé Match Explorer**](https://github.com/studywithprit-cloud/resume-match-explorer) | Give the [live API](https://ai-resume-screener-pm7d.onrender.com/docs) one sample résumé and two very different jobs. Compare the scores. |
| 04 | [**VoteFlow**](https://github.com/studywithprit-cloud/voteflow) | Make a poll for your next anime night. Try voting twice. |
| 05 | [**AquaVision Dashboard**](https://github.com/studywithprit-cloud/aquavision-dashboard) | Explore sample water sensor readings on desktop and mobile. |
| 06 | [**Business Card Studio**](https://github.com/studywithprit-cloud/business-card-studio) | Build a card for your online alias and watch it update as you type. |

### 🕹️ Boss cleared · The 512 MiB limit

My résumé matcher kept running out of memory before it could handle a single upload. I wanted to keep the same MiniLM model and the same scores, so I switched to ONNX Runtime and separated the API from the Streamlit interface.

- **228 MiB** peak memory in a local test with 25 PDF uploads.
- **64/64** synthetic résumé–job pairs matched the original PyTorch scores to two decimal places.

[See the code](https://github.com/studywithprit-cloud/resume-match-explorer/blob/main/src/embedder.py) · [Run the comparison](https://github.com/studywithprit-cloud/resume-match-explorer/blob/main/tests/benchmark.py)

---

**Co-op mode**　 Got a game mechanic you’ve always wanted to build, or an anime I should watch next? [Say hi on LinkedIn ↗](https://www.linkedin.com/in/prit-bhatt-25a892348)
