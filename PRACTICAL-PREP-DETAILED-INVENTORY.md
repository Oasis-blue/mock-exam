# Practical Prep detailed content inventory

Audited from `practical-prep-final (2).html` on the `practical-prep-redesign` branch. This inventory records what is present in the source; it does not move, rewrite, or remove any source content.

## Verified content totals

| Content | Verified total |
|---|---:|
| Physiology and Biochemistry topic records | 25 |
| Guide/lesson sections within those topics | 79 |
| Topic question/answer pairs | 224 |
| Histology atlas slides | 24 |
| Anatomy stations | 21 |
| Mock physiology examination entries | 34 (30 timed stations + 4 applied questions) |
| Physiology picture-gallery images | 55 across 4 galleries |

### Topic records

| Subject | Topic | Lesson sections | Questions |
|---|---|---:|---:|
| Physiology | Blood | 10 | 20 |
| Physiology | Heart, lungs and urine | 3 | 14 |
| Physiology | Muscle and drugs | 3 | 5 |
| Physiology | Nervous system and senses | 3 | 12 |
| Biochemistry | Biochemistry | 3 | 15 |
| Physiology | Examination skills | 2 | 5 |
| Physiology | Nerve, muscle and frog heart | 4 | 16 |
| Biochemistry | Qualitative tests | 1 | 16 |
| Biochemistry | Blood and urine chemistry | 2 | 7 |
| Biochemistry | Blood glucose estimation | 3 | 8 |
| Biochemistry | Absorption spectrum and Beer-Lambert law | 3 | 6 |
| Biochemistry | Amino acid and protein colour tests | 2 | 5 |
| Physiology | Heart, pulse and blood pressure | 4 | 9 |
| Physiology | Lungs and breathing tests | 3 | 7 |
| Physiology | Urine and body fluids | 2 | 5 |
| Physiology | Muscle, nerve and frog heart | 4 | 8 |
| Physiology | Reflexes, sensation and coordination | 3 | 7 |
| Physiology | Eyes, ears and taste | 3 | 7 |
| Biochemistry | Total protein and lab basics | 3 | 6 |
| Physiology | Breathing movements and exercise | 3 | 7 |
| Physiology | Pregnancy test and semen analysis | 2 | 6 |
| Physiology | Past paper questions | 2 | 15 |
| Physiology | More blood tests and questions | 4 | 8 |
| Physiology | Muscle laboratory equipment | 1 | 2 |
| Biochemistry | More biochemistry experiments | 6 | 8 |

Totals by subject:
- Physiology: 17 topic records, 56 lesson sections, 153 questions.
- Biochemistry: 8 topic records, 23 lesson sections, 71 questions.

The source contains overlapping/similar topic names (for example, two records about heart/pulse/blood pressure and two about muscle/nerve/frog heart). Do not merge them based on names alone. Their content and question sets need a deliberate crosswalk.

## Visual and station content

### Histology
- 24 atlas entries, each with two embedded image views, specimen name and identifying features (48 image files).
- A timed histology steeplechase is generated from those atlas entries.

### Anatomy
- 21 stations.
- Each station contains an image, two prompts, two answers and a short explanatory note.
- The existing timed station mode uses a 60-second countdown.

### Physiology picture galleries
- Blood apparatus: 24 entries/images.
- Blood cells: 9 entries/images.
- Muscle and heart equipment and tracings: 12 entries using 19 images (some tracings have two image views).
- Blood pressure and breathing equipment: 3 entries/images.
- Gallery entries include labels and explanatory text; a test mode is available.

### Other image-based practice
- Apparatus and cell identification bank is also present and is used by the timed spotter.
- The separate apparatus/cell identification bank contains 15 images, including the past-paper "Cells A to D" image. It is mapped separately from the galleries.

### Mock physiology examination
- 30 timed stations plus 4 applied questions.
- Station prompts, answers and related image references are present in the source.
- The timed station image references are mapped through the original `MO`, `MQ`, `MA` and `MI` lookups; the 19 associated JPEGs are retained as separate files.

## Existing progress and preferences

- Flashcard recall state is stored in `localStorage.pp`, keyed by the flashcard question text.
- The current recall interval for a card marked “I knew it” is two days.
- Theme preference is stored separately in `localStorage.ppTheme`.
- These keys and their meanings must be preserved or migrated explicitly. Do not clear or rename them during the redesign.
- Navigation/back-stack state is currently in memory and is not persistent progress.

## Existing interactive physiology tools

Keep these as separate, contextual tools initially:
- `cardiac-action-potential.html`
- `ecg-simulator.html`
- `nephron-simulator.html`
- `pv-loop.html`
- `raas-adh-simulator.html`
- `wiggers-diagram.html`

## Migration cautions

1. Keep the original source page unchanged while the replacement is being built.
2. Preserve all 25 topic records, 79 lesson sections and 224 question/answer pairs, including their exact text and associations.
3. Preserve all image-to-label and image-to-explanation associations. Do not optimize or rename image files until a manifest has been generated and verified.
4. Preserve the existing 21 anatomy stations and all 34 mock-exam entries, including order and answer content.
5. Preserve the flashcard and theme storage keys, or implement and test a backwards-compatible migration.
6. Keep similarly named topic records separate until a human-reviewed content crosswalk confirms whether they are duplicates.
7. The counts above are source inventory counts, not a claim that content has already been imported into a replacement application.


## Embedded image payload audit

A source-wide scan found **158 unique embedded JPEG payloads** (approximately 6.7 MB decoded). Their current mapping is:
- Histology atlas: 48 image payloads across 24 entries (two views per entry).
- Anatomy stations: 21 image payloads.
- Apparatus/cell identification bank: 15 image payloads, including the past-paper blood-cell image that was traced to its source reference.
- Named visual galleries: 55 image payloads across 4 galleries (some tracing entries have two views).
- Mock-exam image bank: 19 image payloads, with the original keys retained.
- All 158 image payloads are now mapped to a known content group; the past-paper blood-cell image is linked to its "Cells A to D" prompt.

All 158 image files have been extracted to `practical-prep/assets/images/`. `practical-prep/data/visual-content.json` maps 157 of them to their known content groups and preserves the remaining PQ image as explicitly unassigned. `practical-prep/assets/image-manifest.json` records the source offsets and adjacent source context.

All 158 JPEG payloads have now been extracted byte-for-byte into `practical-prep/assets/images/` and recorded in `practical-prep/assets/image-manifest.json`. Their mapped references are represented in `practical-prep/data/visual-content.json`: 48 histology images, 21 anatomy station images, 14 apparatus-bank images, 55 gallery images, 19 mock-exam images and one past-paper blood-film image. No image payload remains unmapped. The visual preview uses these external files with lazy loading; image optimisation is a separate next pass so the original image quality and labels are not accidentally damaged.


## Current redesign implementation progress

- The preview's Learn area now renders the histology atlas, anatomy stations, apparatus/cell bank, four image galleries and the past-paper blood-film image question from the extracted asset files.
- The Simulator area now has working timed rounds for the 30-station mock physiology examination, 24-slide histology steeplechase, 21 anatomy stations and 14 apparatus/cell spotters. Each station/item uses the source's 60-second timing, with answer reveal and next controls.
- Four additional mock applied questions are available as a separate untimed self-check.
- All 158 image references in the visual data JSON resolve to a committed JPEG file.
- JavaScript syntax was checked after the simulator changes. Browser-level visual and interaction testing on GitHub Pages is still pending.
