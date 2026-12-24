<img src="./route.svg" width="100%" alt="Prit Bhatt — Computer Science student building projects in applied AI, computer vision and full-stack development">

[**Portfolio ↗**](https://kozmik-lojik-github-io.vercel.app/)　 ·　 [**LinkedIn ↗**](https://www.linkedin.com/in/prit-bhatt-25a892348)　 ·　 [**All repositories ↗**](https://github.com/studywithprit-cloud?tab=repositories)

## Hey, I’m Prit 👋

I’m a computer science student building AI tools and interactive web apps with **Python**, **TypeScript**, and **React**. Away from the keyboard, I’m usually halfway through an anime arc or trying to beat a boss one more time. 🎮

I like the moment in a game when a familiar route gets blocked and you have to rethink the map. That’s something you can try in **OptiRoute**. Close a street, then watch A* and Dijkstra find their way around it.

**Current side quest** · Getting AI models to run well on small servers. My latest experiment was fitting a résumé matcher into 512 MiB.

## Projects to explore

| Project | Try this |
| :--- | :--- |
| [**OptiRoute**](https://github.com/studywithprit-cloud/optiroute) | Block a road and compare how A* and Dijkstra reroute a delivery. [See the routing tests](https://github.com/studywithprit-cloud/optiroute/blob/main/src/engine/simulation.test.ts) |
| [**Résumé Match Explorer**](https://github.com/studywithprit-cloud/resume-match-explorer) | Compare the same sample résumé with two job descriptions. [Try the API](https://ai-resume-screener-pm7d.onrender.com/docs) |
| [**Guardian AI**](https://github.com/studywithprit-cloud/guardian-ai) | Follow a simulated trade through risk checks and see how a Solidity contract handles a repeated instruction. [Read the tests](https://github.com/studywithprit-cloud/guardian-ai/blob/main/contracts/test/RiskRouter.test.js) |
| [**VoteFlow**](https://github.com/studywithprit-cloud/voteflow) | Create a poll, cast a vote, then try voting again from the same account. |
| [**AquaVision Dashboard**](https://github.com/studywithprit-cloud/aquavision-dashboard) | Explore sample water sensor readings and compare the dashboard on mobile and desktop. |
| [**Business Card Studio**](https://github.com/studywithprit-cloud/business-card-studio) | Change your contact details and watch the card preview update as you type. |

## Getting MiniLM to fit in 512 MiB

My résumé matcher ran out of memory on Render before it could serve its first request. I kept the same MiniLM model, switched inference to ONNX Runtime, and separated the API dependencies from the Streamlit interface.

The local API peaked at **228 MiB** during **25 PDF uploads**. Across **64 synthetic résumé–job pairs**, the ONNX and PyTorch scores matched to two decimal places. That experiment measured how well the switch preserved scores. It doesn’t tell us how someone would perform in a job.

[Explore the ONNX code](https://github.com/studywithprit-cloud/resume-match-explorer/blob/main/src/embedder.py) · [Run the comparison](https://github.com/studywithprit-cloud/resume-match-explorer/blob/main/tests/benchmark.py)

---

Working on computer vision, routing, or running models on small servers? [I’d love to compare notes.](https://www.linkedin.com/in/prit-bhatt-25a892348)
