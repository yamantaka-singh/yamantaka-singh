<!-- Diagrams are hand-built animated SVGs. Regenerate with:
     uv run --with fonttools --with brotli python scripts/profile_svg/build.py -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/hero-light.svg">
  <img alt="Mrityunjay Singh, AI systems engineer. Builds machine-learning systems that run somewhere real." src="assets/svg/hero-dark.svg" width="100%">
</picture>

<p>
  <a href="mailto:mrityunjaysinght2005@gmail.com"><kbd>Email</kbd></a>
  <a href="https://linkedin.com/in/yamantakasingh"><kbd>LinkedIn</kbd></a>
  <a href="RESUME.pdf"><kbd>Resume</kbd></a>
  <a href="https://gitglobe-yd-mj.vercel.app"><kbd>GitGlobe live</kbd></a>
  <a href="https://hackerrank.com/profile/25bai70030"><kbd>HackerRank</kbd></a>
</p>

Second-year CS (AI & ML) student at Chandigarh University. At [Gluvok](https://github.com/gluvok) I work alongside the founding engineer on a number-plate reader on a Raspberry Pi 5, the controller that weighs trucks beside it, and the cloud app they report to. Most of my code is written through Claude Code agents; the specs, tests and reviews that decide what ships are mine.

## Systems

<a href="https://github.com/gluvok">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/pipeline-light.svg">
  <img alt="Gluvok pipeline: camera frames go to Argus for plate reading, Hermes on a Raspberry Pi 5 weighs the truck, and if the cloud link drops the weighment waits in a SQLite outbox with an idempotency key and retries until Janus acknowledges it." src="assets/svg/pipeline-dark.svg" width="100%">
</picture>
</a>

<p>
<a href="https://github.com/yamantaka-singh/unlearn-shield"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-unlearn-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-unlearn-light.svg">
  <img alt="UnlearnShield: delete one person's data from a trained fraud model by rolling back and retraining a single shard, then signing an erasure certificate." src="assets/svg/card-unlearn-dark.svg" width="49%">
</picture></a>
<a href="https://gitglobe-yd-mj.vercel.app"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-gitglobe-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-gitglobe-light.svg">
  <img alt="GitGlobe: an LLM teacher grades repositories, a student model spreads the grades to all of open source with stars hidden, and the result is laid out as a 3-D map." src="assets/svg/card-gitglobe-dark.svg" width="49%">
</picture></a>
</p>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-bas-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-bas-light.svg">
  <img alt="BAS: watches an astronaut run a lab protocol and writes a signed step log instead of video, flagging skipped, retried or out-of-order steps." src="assets/svg/card-bas-dark.svg" width="49%">
</picture>
<a href="https://github.com/gluvok/argus/pull/41"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-argus-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-argus-light.svg">
  <img alt="Argus to Rust: the number-plate reader rewritten in Rust and checked image by image against the Python service it replaces." src="assets/svg/card-argus-dark.svg" width="49%">
</picture></a>
</p>

## Upstream

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/upstream-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/upstream-light.svg">
  <img alt="Pull requests to Scrapling, MusicBrainz Picard, Netflix Metaflow and ListenBrainz Mobile, drawn as a git graph." src="assets/svg/upstream-dark.svg" width="100%">
</picture>

| Project | What I changed |
| :-- | :-- |
| [Scrapling](https://github.com/D4Vinci/Scrapling) | MCP server over HTTP now requires a token and binds to localhost by default ([#414](https://github.com/D4Vinci/Scrapling/pull/414)); `find`/`find_all` keep multi-class elements and escape CSS values ([#417](https://github.com/D4Vinci/Scrapling/pull/417)) |
| [MusicBrainz Picard](https://github.com/metabrainz/picard) | Honours server rate-limit headers without burning retries ([#3693](https://github.com/metabrainz/picard/pull/3693)); multi-value artists and MBIDs seeded on submit ([#3695](https://github.com/metabrainz/picard/pull/3695), [#3701](https://github.com/metabrainz/picard/pull/3701)); ID3v2.3 files no longer show as modified on load ([#3698](https://github.com/metabrainz/picard/pull/3698)) |
| [Netflix Metaflow](https://github.com/Netflix/metaflow) | In review: `@pypi` accepts `==` pins ([#3502](https://github.com/Netflix/metaflow/pull/3502)); config no longer overwritten after answering No ([#3501](https://github.com/Netflix/metaflow/pull/3501)) |
| [ListenBrainz Mobile](https://github.com/metabrainz/listenbrainz-mobile) | In review: profile links, a "user not found" page and three build and test fixes ([#781–#785](https://github.com/metabrainz/listenbrainz-mobile/pulls?q=is%3Apr+author%3Ayamantaka-singh)) |

## Method

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/method-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/method-light.svg">
  <img alt="agentic-dev loop: spec, builder, reviewer and security sub-agents, then a scripted gate that sends work without evidence back to the builder and ships work with evidence as a reviewable pull request." src="assets/svg/method-dark.svg" width="100%">
</picture>

## Research

**Provisional patent, first-named inventor.** *Real-Time Cognitive State Estimation & Environmental Modulation.* Indian Patent Office, application `IN202611015895`, filed 12 February 2026 (Project S.A.G.E.). A hardware-agnostic "cognitive digital twin" of an operator, built from sensor fusion and closed-loop feedback with consent-bounded fail-safes. I led a team of three through filing and wrote the RCT protocol and its statistical analysis plan.

**Lead author.** *Cognitive Architecture and Stochastic Algorithmic Reinforcement: A Systems Model of Adolescent Vulnerability.* Singh, Dabas & Kanan, SSRN, 2026.

## Stack

| Area | Tools |
| :-- | :-- |
| Languages | Python, TypeScript, JavaScript, C++, C, SQL, Bash, GLSL |
| AI and ML | PyTorch, XGBoost, scikit-learn, NumPy, computer vision, OCR, MediaPipe, distillation |
| Inference | OpenVINO, ONNX Runtime, YOLO, Raspberry Pi 5, Docker |
| Agents | Claude Code, MCP, multi-agent workflows, skills and hooks, structured outputs |
| Backend and ops | FastAPI, PostgreSQL, SQLite, GitHub Actions, pytest, Cloudflare Workers, Supabase, Google Cloud |
| Security | Ed25519, Merkle proofs, RLS and RBAC, rate limiting, idempotent APIs |

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-olive-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="profile-3d-contrib/profile-paper-light.svg">
  <img alt="3D contribution graph, updated nightly" src="profile-3d-contrib/profile-olive-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg">
  <img alt="Contribution grid eaten by a snake" src="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg" width="100%">
</picture>

<sub>B.E. (Hons.) Computer Science (AI & ML), Chandigarh University, 2025–2029</sub>
