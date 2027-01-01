# Practical Prep redesign

## Working branch

`practical-prep-redesign` (branched from `main`). This work is isolated from the live/default branch. Do not merge or replace the current Practical Prep until the replacement has been tested.

## Product direction

Practical Prep should support the full student journey:

1. **Study** — structured practical guides grouped by subject.
2. **Learn** — visual atlases, apparatus/specimen recognition, explanations and interactive demonstrations.
3. **Practise** — flashcards, topic questions and untimed identification practice.
4. **Simulator** — timed spotters, steeplechase and full mock practical examinations.

The four areas should be connected around shared subject/topic content rather than duplicated as separate content libraries.

## Subject organization

- Physiology
- Biochemistry
- Anatomy
- Histology

A subject/topic should be the stable content identity. Study notes, visual resources, flashcards, quizzes and simulator stations should reference that identity.

## Existing material to preserve and map

- Existing Practical Prep guides, question banks and flashcards.
- Histology atlas and histology steeplechase.
- Apparatus and blood-cell identification.
- Anatomy stations.
- Physiology picture galleries and tests.
- Mock physiology examination and applied questions.
- Existing progress and theme preferences.

Standalone interactive physiology pages already in the repository:

- `cardiac-action-potential.html`
- `ecg-simulator.html`
- `nephron-simulator.html`
- `pv-loop.html`
- `raas-adh-simulator.html`
- `wiggers-diagram.html`

Keep these as independent, on-demand tools initially; link them from the relevant learning topics. Do not duplicate their code inside the main page.

## Technical audit

- `practical-prep-final (2).html` is approximately 9.04 MB.
- The large size is primarily embedded image data in long JavaScript strings. Optimize/externalize these assets before adding more content.
- The main `index.html` is approximately 66 KB.
- The six standalone physiology tools total approximately 64 KB.
- The repository currently contains static HTML/JS files. No `package.json`, Vite/Next configuration, Wrangler configuration, or GitHub Actions workflow was found in the repository tree.
- Deployment clarification supplied by the project owner: the site is hosted with GitHub Pages; Cloudflare is used for DNS, with the repository's `CNAME` pointing to `mock.alexokoh.com.ng`. Do not introduce Cloudflare Pages or a build pipeline for this redesign. Keep the replacement static-friendly and verify the GitHub Pages publishing source before any production merge.

## Architecture recommendation

Do not migrate the whole DxDrill application to Next.js as part of this redesign.

First build a modular, static-friendly Practical Prep experience. React + Vite is a reasonable option if the content and interaction complexity justifies a build pipeline, but the framework choice must not precede the content and asset audit. A static implementation fits the existing GitHub Pages hosting model; Cloudflare remains DNS-only.

Keep the current app entry point and current Practical Prep page untouched while the replacement is developed on this branch.

## Asset and branding requirements

- Reuse the existing DxDrill logo from the main app; do not invent a new mark.
- Establish one shared logo asset and consistent header/navigation styling.
- Extract embedded practical images into appropriately named files.
- Prefer optimized WebP/AVIF where browser support and source quality allow; preserve a suitable fallback.
- Use thumbnails/lazy loading for large atlases and specimen collections.
- Keep image paths stable and avoid embedding large base64 images in application code.

## Data and compatibility requirements

Before replacing the current page, document how progress, remembered flashcards, theme preferences and any server-backed content are stored. Preserve existing student progress and avoid silently resetting localStorage or server data.

## Delivery sequence

1. Inventory every existing practical topic, activity, image and question set.
2. Map each item to subject/topic and to Study, Learn, Practise or Simulator.
3. Extract and optimize assets; verify image-to-content mapping.
4. Build the new responsive navigation and topic experience on this branch.
5. Integrate the existing simulators through contextual links.
6. Optimise the extracted JPEGs into smaller responsive formats without changing image associations.
7. Test mobile layout, keyboard/accessibility, navigation, scoring, persistence and loading performance.
8. Verify the GitHub Pages publishing branch/folder and confirm the redesigned page is tested from a safe preview before production merge.
9. Only merge to the default branch after review and regression checks.

## Current implementation progress

- A detailed source inventory is recorded in `PRACTICAL-PREP-DETAILED-INVENTORY.md`.
- The 25 Physiology/Biochemistry topic records have been extracted without rewriting their lesson or question text into `practical-prep/data/topics.json` (79 lesson sections and 224 question/answer pairs). All eight lesson-level image associations are retained.
- All 158 embedded JPEG payloads have been extracted byte-for-byte into `practical-prep/assets/images/`. The source-traceable manifest and structured visual-content map connect all 158 images to histology, anatomy, apparatus/cell identification, four visual galleries, mock-exam stations and the past-paper blood-film question.
- The 30 timed mock stations and four applied questions are mapped in `practical-prep/data/visual-content.json`. The preview includes a 60-second-per-station timed flow, model-answer reveal and untimed applied-question review.
- The original DxDrill header logo has been extracted from the main app into `practical-prep/assets/dxdrill-logo.png` and is reused by the preview.
- A first interactive, static preview exists at `practical-prep-preview/index.html`. It provides Study and Practise views over the extracted topic data, and Learn now renders the extracted histology atlas, anatomy stations, apparatus bank and four visual galleries using separate image files. The six standalone physiology tools remain contextual links. The 30-station timed mock physiology round, four applied questions, 24-slide histology steeplechase, 21-station anatomy round and 15-item apparatus/cell spotter are now integrated into the preview, each with the source's 60-second station/item timing and mapped images. The six standalone physiology tools remain contextual links. Study guide headings and numbered steps are rendered as formatted content. Topic quizzes use same-topic distractors and correct/incorrect feedback. Existing flashcard/theme storage keys are preserved.
- The preview is not the production Practical Prep page and has not been published to the live GitHub Pages site.

## Safety boundary

No changes to `main`, the existing `index.html`, or the existing Practical Prep page are authorized by this plan. The redesign branch is the safe workspace.
