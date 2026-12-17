<!-- Visuals are hand-built animated SVGs. Regenerate with:
     uv run --with fonttools --with brotli python scripts/profile_svg/build.py -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/hero-light.svg">
  <img alt="Mrityunjay Singh, AI Systems Engineer: edge AI, ML systems, agents and MCP, MLOps." src="assets/svg/hero-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="mailto:mrityunjaysinght2005@gmail.com"><kbd>&nbsp;EMAIL&nbsp;</kbd></a>&nbsp;
  <a href="https://linkedin.com/in/yamantakasingh"><kbd>&nbsp;LINKEDIN&nbsp;</kbd></a>&nbsp;
  <a href="RESUME.pdf"><kbd>&nbsp;RESUME&nbsp;</kbd></a>&nbsp;
  <a href="https://gitglobe-yd-mj.vercel.app"><kbd>&nbsp;GITGLOBE&nbsp;LIVE&nbsp;</kbd></a>&nbsp;
  <a href="https://hackerrank.com/profile/25bai70030"><kbd>&nbsp;HACKERRANK&nbsp;</kbd></a>
</p>

Second-year CS (AI & ML) student at Chandigarh University. I build machine-learning systems that run somewhere real: at **[Gluvok](https://github.com/gluvok)** I work alongside the founding engineer on a number-plate reader on a Raspberry Pi 5, the controller that weighs trucks beside it, and the cloud app they report to. Most of my code is written through Claude Code agents; the specs, tests and reviews that decide what ships are mine.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-01-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-01-light.svg">
  <img alt="01 Systems: running somewhere real" src="assets/svg/section-01-dark.svg" width="100%">
</picture>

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

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-02-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-02-light.svg">
  <img alt="02 Upstream: fixes in projects I don't own" src="assets/svg/section-02-dark.svg" width="100%">
</picture>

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
| [ListenBrainz Mobile](https://github.com/metabrainz/listenbrainz-mobile) | In review: profile links, a "user not found" page and three build/test fixes ([#781–#785](https://github.com/metabrainz/listenbrainz-mobile/pulls?q=is%3Apr+author%3Ayamantaka-singh)) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-03-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-03-light.svg">
  <img alt="03 Method: spec first, agent executes, evidence decides" src="assets/svg/section-03-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/method-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/method-light.svg">
  <img alt="agentic-dev loop: spec, builder, reviewer and security sub-agents, then a scripted gate that sends work without evidence back to the builder and ships work with evidence as a reviewable pull request." src="assets/svg/method-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-04-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-04-light.svg">
  <img alt="04 Research: patent and paper" src="assets/svg/section-04-dark.svg" width="100%">
</picture>

**Provisional patent, first-named inventor.** *Real-Time Cognitive State Estimation & Environmental Modulation.* Indian Patent Office, application `IN202611015895`, filed 12 February 2026 (Project S.A.G.E.). A hardware-agnostic "cognitive digital twin" of an operator, built from sensor fusion and closed-loop feedback with consent-bounded fail-safes. I led a team of three through filing and wrote the RCT protocol and its statistical analysis plan.

**Lead author.** *Cognitive Architecture and Stochastic Algorithmic Reinforcement: A Systems Model of Adolescent Vulnerability.* Singh, Dabas & Kanan, SSRN, 2026.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-05-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-05-light.svg">
  <img alt="05 Stack" src="assets/svg/section-05-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/stack-light.svg">
  <img alt="Languages: Python, TypeScript, JavaScript, C++, C, SQL, Bash, GLSL. AI/ML: PyTorch, XGBoost, scikit-learn, NumPy, computer vision, OCR, MediaPipe, distillation. Inference: OpenVINO, ONNX Runtime, YOLO, Raspberry Pi 5, Docker. Agents: Claude Code, MCP. Backend: FastAPI, PostgreSQL, SQLite, GitHub Actions, Cloudflare Workers, Supabase. Security: Ed25519, Merkle proofs, RLS/RBAC." src="assets/svg/stack-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/section-06-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/section-06-light.svg">
  <img alt="06 Activity: regenerated nightly" src="assets/svg/section-06-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-view.svg">
  <source media="(prefers-color-scheme: light)" srcset="profile-3d-contrib/profile-gitblock.svg">
  <img alt="3D contribution graph" src="profile-3d-contrib/profile-night-view.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg">
  <img alt="Contribution grid eaten by a snake" src="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/footer-light.svg">
  <img alt="Signed, Mrityunjay Singh. B.E. (Hons.) Computer Science (AI and ML), Chandigarh University, 2025 to 2029." src="assets/svg/footer-dark.svg" width="100%">
</picture>
