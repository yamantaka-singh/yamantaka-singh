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
  <a href="https://gitglobe.yamantakasingh.workers.dev"><kbd>GitGlobe live</kbd></a>
  <a href="https://hackerrank.com/profile/25bai70030"><kbd>HackerRank</kbd></a>
</p>

Second-year CS (AI & ML) student at Chandigarh University. I find what breaks in real machine-learning systems and fix it.

- At [Gluvok](https://github.com/gluvok) I collaborate with the founding engineer on a number-plate reader on a Raspberry Pi 5, the controller that weighs trucks beside it, and the cloud app they report to.
- I'm a collaborator on [MusicBrainz Picard](https://github.com/metabrainz/picard), run by MetaBrainz, a [Google Summer of Code](https://wiki.musicbrainz.org/gsoc) organisation.
- Claude Code agents write most of my code; I own the specs, tests and reviews that decide what ships.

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
<a href="https://gitglobe.yamantakasingh.workers.dev"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-gitglobe-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-gitglobe-light.svg">
  <img alt="GitGlobe: an LLM teacher grades repositories, a student model spreads the grades to all of open source with stars hidden, and the result is laid out as a 3-D map." src="assets/svg/card-gitglobe-dark.svg" width="49%">
</picture></a>
</p>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-bas-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-bas-light.svg">
  <img alt="BAS: logs each step of a lab procedure from a camera into a signed record, as done, skipped, retried or out of order. The step model is not trained yet." src="assets/svg/card-bas-dark.svg" width="49%">
</picture>
<a href="https://github.com/gluvok/argus/pull/41"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-argus-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/card-argus-light.svg">
  <img alt="Argus to Rust: the number-plate reader rewritten in Rust and checked image by image against the Python service it replaces." src="assets/svg/card-argus-dark.svg" width="49%">
</picture></a>
</p>

Also live: [Thikana](https://thikana.yamantakasingh.workers.dev), which finds a free lecture hall at Chandigarh University, now or later today ([code](https://github.com/yamantaka-singh/thikana)).

In progress: **Daraar**, pothole detection for a Raspberry Pi 5 vehicle box. My fine-tuned RF-DETR finds more potholes on cameras it has never seen, but it also raises more false alarms than the limit I set, so the old model stays for now.

## Upstream

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/upstream-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/svg/upstream-light.svg">
  <img alt="Merged and open pull requests to Scrapling, MusicBrainz Picard, ListenBrainz, Netflix Metaflow, Django and FOSSology, drawn as a git graph." src="assets/svg/upstream-dark.svg" width="100%">
</picture>

| Project | What I changed |
| :-- | :-- |
| [Scrapling](https://github.com/D4Vinci/Scrapling) | MCP server over HTTP now requires a token and binds to localhost by default ([#414](https://github.com/D4Vinci/Scrapling/pull/414)); `find`/`find_all` keep multi-class elements and escape CSS values ([#417](https://github.com/D4Vinci/Scrapling/pull/417)) |
| [MusicBrainz Picard](https://github.com/metabrainz/picard) | Honours server rate-limit headers without burning retries ([#3693](https://github.com/metabrainz/picard/pull/3693)); multi-value artists and MBIDs seeded on submit ([#3695](https://github.com/metabrainz/picard/pull/3695), [#3701](https://github.com/metabrainz/picard/pull/3701)); credited names kept when an artist is linked ([#3704](https://github.com/metabrainz/picard/pull/3704)); two instances starting at once no longer crash or drop files ([#3699](https://github.com/metabrainz/picard/pull/3699), [#3714](https://github.com/metabrainz/picard/pull/3714)); ratings survive clearing tags ([#3731](https://github.com/metabrainz/picard/pull/3731)); ID3v2.3 files no longer show as modified on load ([#3698](https://github.com/metabrainz/picard/pull/3698)). [All merged](https://github.com/metabrainz/picard/pulls?q=is%3Apr+author%3Ayamantaka-singh+is%3Amerged) |
| [ListenBrainz Server](https://github.com/metabrainz/listenbrainz-server) | Last.fm import errors now say what went wrong when the API replies with nothing ([#4178](https://github.com/metabrainz/listenbrainz-server/pull/4178)). In review: delete every listen of a song ([#4191](https://github.com/metabrainz/listenbrainz-server/pull/4191)), zoom on the artist map ([#4188](https://github.com/metabrainz/listenbrainz-server/pull/4188)) |
| [ListenBrainz Mobile](https://github.com/metabrainz/listenbrainz-mobile) | In review: profile links, a "user not found" page and three build and test fixes ([#781–#785](https://github.com/metabrainz/listenbrainz-mobile/pulls?q=is%3Apr+author%3Ayamantaka-singh)) |
| [Netflix Metaflow](https://github.com/Netflix/metaflow) | In review: `@pypi` accepts `==` pins ([#3502](https://github.com/Netflix/metaflow/pull/3502)); config no longer overwritten after answering No ([#3501](https://github.com/Netflix/metaflow/pull/3501)) |
| [Django](https://github.com/django/django) | In review: changing an indexed column to a non-deterministic collation no longer fails on PostgreSQL ([#22521](https://github.com/django/django/pull/22521)) |
| [FOSSology](https://github.com/fossology/fossology) | In review: ignored folders are skipped for version-control, server and API uploads too ([#4186](https://github.com/fossology/fossology/pull/4186), [#4189](https://github.com/fossology/fossology/pull/4189)); searching user findings no longer fails ([#4206](https://github.com/fossology/fossology/pull/4206)) |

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
| AI and ML | PyTorch, XGBoost, scikit-learn, NumPy, computer vision, OCR, MediaPipe, distillation, embeddings, Qdrant |
| Inference | OpenVINO, ONNX Runtime, YOLO, Raspberry Pi 5, Docker |
| Agents | Claude Code, MCP, multi-agent orchestration, skills and hooks, LLM APIs, structured outputs, n8n |
| Backend and ops | FastAPI, PostgreSQL, SQLite, GitHub Actions, pytest, Cloudflare Workers, Supabase, Google Cloud |
| Frontend | React, Next.js, Vite, Tailwind CSS, shadcn/ui, Three.js, WebGL, Playwright |
| Security | Ed25519, Merkle proofs, RLS and RBAC, rate limiting, idempotent APIs |

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg">
  <img alt="Contribution grid eaten by a snake" src="https://raw.githubusercontent.com/yamantaka-singh/yamantaka-singh/output/github-snake.svg" width="100%">
</picture>

<sub>B.E. (Hons.) Computer Science (AI & ML), Chandigarh University, 2025–2029</sub>
