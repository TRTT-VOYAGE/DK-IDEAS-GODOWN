# T-3 Fork Idea Extraction — Batch 01 (10 repositories)

**Date:** 2026-12-04  
**Scope:** First 10 repositories from the current public fork-search result set.  
**Method:** Confirm fork status and upstream parent from GitHub repository metadata; record default branch and README blob; inspect README for concept-level opportunities; check whether a root LICENSE file exists. No code or assets copied; no source repository changed.

## Batch outcome

- Repositories inspected: **10**
- Fork flag and upstream parent: **10/10 verified**
- Default branch and README blob: **10/10 recorded**
- Source branch-head commit: **NOT VERIFIED**
- SPDX metadata: Apache-2.0 (1), MIT (3), CC-BY-4.0 (1), CC-BY-SA-4.0 (1), NOASSERTION (2), missing (2), based on GitHub API metadata.
- Root LICENSE file present: **4/10**; missing at root does not prove no license exists elsewhere or in upstream.
- README-level idea summaries: **10/10**
- Duplicate review, full license text review, security scan, dependency scan: **NOT TESTED**.

## Source idea cards

## 01. opencv
- Repository: https://github.com/TRTT-VOYAGE/opencv
- Verified upstream parent: https://github.com/opencv/opencv
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `5.x`
- README blob SHA: `4a77ce42a2d75691823c53f34c7622366e23b16b`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `Apache-2.0`
- Root LICENSE file: present, blob `d645695673349e3947e8e5ae42332d0ac3164cd7`
- Idea extracted from README: Computer-vision capabilities and reusable visual-processing pipelines; candidate uses include OCR, visual search and privacy-aware media utilities.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; code reuse still needs notice and compatibility review

## 02. free-programming-books
- Repository: https://github.com/TRTT-VOYAGE/free-programming-books
- Verified upstream parent: https://github.com/EbookFoundation/free-programming-books
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `main`
- README blob SHA: `4381df60280381cac21503d7ad91ac0babf17936`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `CC-BY-4.0`
- Root LICENSE file: present, blob `10fabd90118f7ce38bb2e4753e105e744442a429`
- Idea extracted from README: Multilingual curated learning-resource directory with a searchable static catalogue; a TRTT adaptation could be a sourced learning-resource hub.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; attribution and ShareAlike obligations must be reviewed

## 03. project-based-learning
- Repository: https://github.com/TRTT-VOYAGE/project-based-learning
- Verified upstream parent: https://github.com/practical-tutorials/project-based-learning
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `b5906c7ef98aa98401f51d10469da76eaa288091`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `MIT`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Project-led learning paths across programming languages; a TRTT adaptation could connect guided build journeys to real products and exercises.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; code reuse still needs notice and compatibility review

## 04. computer-science-flash-cards
- Repository: https://github.com/TRTT-VOYAGE/computer-science-flash-cards
- Verified upstream parent: https://github.com/jwasham/computer-science-flash-cards
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `main`
- README blob SHA: `0559537af3123b81d9280dd2973f931036fb961c`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `CC-BY-SA-4.0`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Desktop/mobile flashcards and quizzes for CS concepts, algorithms and code; upstream README describes Python, Flask and SQLite.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; attribution and ShareAlike obligations must be reviewed

## 05. termux-packages
- Repository: https://github.com/TRTT-VOYAGE/termux-packages
- Verified upstream parent: https://github.com/termux/termux-packages
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `5c23ed263ac8e99d27ea8114c807833d89f4d79d`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `NOASSERTION`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Android terminal package build ecosystem; possible pattern is reproducible mobile utility packaging, but code reuse is blocked pending license review.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: HOLD — no recognized license metadata; do not copy code/assets

## 06. code-catalog-python
- Repository: https://github.com/TRTT-VOYAGE/code-catalog-python
- Verified upstream parent: https://github.com/jwasham/code-catalog-python
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `ee1a45199480bc4346beb1b16494c78ef9fcc9a2`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `null`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Compact Python algorithms/data-structures review catalogue; possible TRTT use is an interview/practice knowledge module, subject to license verification.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: HOLD — no recognized license metadata; do not copy code/assets

## 07. CS-Notes
- Repository: https://github.com/TRTT-VOYAGE/CS-Notes
- Verified upstream parent: https://github.com/CyC2018/CS-Notes
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `2f21e6ccaf70ba52144c1664581d119dc83258af`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `null`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Structured CS study notes spanning algorithms, operating systems, networks, OOP, databases, Java and system design.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: HOLD — no recognized license metadata; do not copy code/assets

## 08. Python
- Repository: https://github.com/TRTT-VOYAGE/Python
- Verified upstream parent: https://github.com/TheAlgorithms/Python
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `e9a19fa15499332843dd51e0c9bced3b0b750988`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `MIT`
- Root LICENSE file: not found at root; alternate paths/upstream terms still require review
- Idea extracted from README: Language-specific algorithm and data-structure implementations with contribution/testing patterns; possible TRTT use is a vetted reference.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; code reuse still needs notice and compatibility review

## 09. javascript-algorithms
- Repository: https://github.com/TRTT-VOYAGE/javascript-algorithms
- Verified upstream parent: https://github.com/trekhleb/javascript-algorithms
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `master`
- README blob SHA: `0eef20119a77bd3c9f533908409be8b4d57fd409`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `MIT`
- Root LICENSE file: present, blob `e7885bd74b46f9e23f1ad796fdc1d89250a99fe4`
- Idea extracted from README: Illustrated JavaScript algorithms/data structures with explanations and multi-language learning references.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: idea only; code reuse still needs notice and compatibility review

## 10. pytorch
- Repository: https://github.com/TRTT-VOYAGE/pytorch
- Verified upstream parent: https://github.com/pytorch/pytorch
- GitHub fork flag: `true` (verified in repository API)
- Default branch: `main`
- README blob SHA: `ba8042230e7e1ee0c64ada29878aac14773b328c`
- Source branch-head commit: **NOT VERIFIED in this batch**
- SPDX metadata: `NOASSERTION`
- Root LICENSE file: present, blob `c23172f7aff0254e4f0f163fb2e6e355cbaec5f4`
- Idea extracted from README: GPU tensor computation and neural-network/autograd framework; candidate use is an AI/ML capability integration study, not code redistribution.
- Duplicate review: **PENDING**
- Security/dependency review: **NOT TESTED**
- Reuse: HOLD — no recognized license metadata; do not copy code/assets


## Decision

**PARTIAL PASS / HOLD FOR PROMOTION.** All ten are confirmed forks with parent links and README evidence. The ideas are candidates, not approved product specifications. No source code was copied. The NOASSERTION and missing SPDX cases are blocked from code reuse; other licenses still require full notice/attribution compatibility review. Deduplication and security review must complete before OS-AI promotion.
