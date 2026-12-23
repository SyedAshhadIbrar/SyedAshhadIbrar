<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SyedAshhadIbrar/SyedAshhadIbrar/refs/heads/main/dark_mode.svg" />
  <img alt="Syed Ashhad Ibrar, AI/ML &amp; LLM Engineer: an animated agent graph from query to grounded answer" src="https://raw.githubusercontent.com/SyedAshhadIbrar/SyedAshhadIbrar/refs/heads/main/light_mode.svg" width="100%" />
</picture>

<a href="https://www.linkedin.com/in/syed-ashhad-ibrar/"><img src="https://img.shields.io/badge/LinkedIn-syed--ashhad--ibrar-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/></a>
<a href="mailto:syedashhadibrar8@gmail.com"><img src="https://img.shields.io/badge/Email-say%20hi-D14836?style=flat-square&logo=gmail&logoColor=white"/></a>
<img src="https://img.shields.io/badge/status-open%20to%20remote%20AI%2FML%20roles-39ff88?style=flat-square&labelColor=06090d"/>

</div>

### `> system_prompt.md`

I build **classical ML models, RAG pipelines, multi-agent systems, and the eval harnesses that keep them honest.**
I learned to work this way in **healthcare AI**, where a confident wrong answer is a real risk and evaluation is mandatory.

> **Currently:** multi-agent systems, grounded RAG, and LLM fine-tuning and evaluation.
> **Open to:** remote AI/ML and LLM engineering roles, and open-source collaborations.

### `> tools.json`

<img src="https://go-skill-icons.vercel.app/api/icons?i=python,pytorch,tensorflow,sklearn,jupyter,fastapi,streamlit,gradio,docker,postgresql,aws,gcp&perline=12" />

```ini
[ml]        scikit-learn · xgboost · lightgbm · catboost · pandas · numpy
[llm]       langchain · llamaindex · hugging-face · vector-dbs · tool-using agents
[evals]     ragas · deepeval · langsmith · langfuse · pytest · golden datasets
[serving]   fastapi · docker · postgresql · aws · gcp
```

### `> agents.deployed()`

| | Agent | Task | Built with |
|---|---|---|---|
| 🩺 | [**PostCareAI**](https://github.com/SyedAshhadIbrar/PostCareAI) | Clinician-supervised post-operative patient follow-up | Multi-agent · multimodal LLMs |
| ⚖️ | [**ActLens**](https://github.com/SyedAshhadIbrar/ActLens) | Citation-backed EU AI Act compliance assistant | LangChain · hybrid RAG |
| 🧪 | [**clinicdoc**](https://github.com/SyedAshhadIbrar/clinicdoc) | Audits clinical NLP datasets before training | Python · offline, deterministic |
| 🎯 | [**Surgical Tool Navigation**](https://github.com/SyedAshhadIbrar/Aruco-Marker-Based-Surgical-Tool-Navigation-System) | Real-time surgical tool tracking with AR guidance | OpenCV · ArUco |

### `> pytest evals/principles.py -v`

```console
collected 4 items

test_eval_first ................ PASSED   no change ships unless a metric moved
test_ground_every_answer ....... PASSED   if it can't cite a source, it doesn't say it
test_reproducible_by_default ... PASSED   pinned data, versioned prompts, fixed test sets
test_humans_stay_in_loop ....... PASSED   where mistakes are costly, experts decide

============================ 4 passed in 0.01s ============================
```

<div align="center"><sub>Agent trace above refreshes daily via GitHub Actions · <code>gen.py</code> draws the graph</sub></div>
