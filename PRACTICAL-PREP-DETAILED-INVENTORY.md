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
| Physiology picture-gallery images | 45 across 3 galleries |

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
- 24 atlas entries, each with an embedded image, specimen name and identifying features.
- A timed histology steeplechase is generated from those atlas entries.

### Anatomy
- 21 stations.
- Each station contains an image, two prompts, two answers and a short explanatory note.
- The existing timed station mode uses a 60-second countdown.

### Physiology picture galleries
- Blood apparatus: 24 images.
- Blood cells: 9 images.
- Muscle and heart equipment and tracings: 12 images.
- Gallery entries include labels and explanatory text; a test mode is available.

### Other image-based practice
- Apparatus and cell identification bank is also present and is used by the timed spotter.
- Its exact distinct-image count and overlap with the galleries still need a separate image-reference audit. Do not add its images to the totals above until duplicates and shared references have been resolved.

### Mock physiology examination
- 30 timed stations plus 4 applied questions.
- Station prompts, answers and related image references are present in the source.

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

A source-wide scan found **158 unique embedded JPEG payloads** (approximately 6.7 MB decoded). The clearly identified collections account for:
- Histology atlas: 48 image payloads across 24 entries (two image variants per entry).
- Anatomy stations: 21 image payloads.
- Apparatus/cell identification bank: 14 image payloads.
- Named Physiology galleries: 45 image payloads.
- Mock-exam image lookup: 19 image payloads.

The remaining 11 payloads occur in other embedded content/reference structures and still need to be traced to their exact labels and uses. Do not discard them as duplicates or orphaned files without checking those references.

The first preview intentionally does not copy these embedded images yet. Image extraction must be accompanied by a manifest that records the original data reference, displayed label, related topic/station, and any secondary/answer image. This is necessary to avoid pairing a correct label with the wrong specimen or diagram.
