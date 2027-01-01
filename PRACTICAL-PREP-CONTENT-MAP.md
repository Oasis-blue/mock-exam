# Practical Prep content map

This is the first-pass mapping of the existing page into the proposed student journey. It is a navigation map, not a claim that every topic has been fully audited or that content has already moved.

| Existing material | Subject | Primary destination | Related destination |
|---|---|---|---|
| Physiology practical topics and guides | Physiology | Study | Learn, Practise |
| Biochemistry practical topics and guides | Biochemistry | Study | Learn, Practise |
| Histology atlas and slide features | Histology | Learn | Study, Practise |
| Histology steeplechase | Histology | Simulator | Learn (integrated 60-second round) |
| Apparatus and cells picture identification | Physiology / practical skills | Learn | Practise, Simulator (integrated 60-second spotter) |
| Anatomy stations and station questions | Anatomy | Learn | Simulator (integrated 60-second round) |
| Physiology picture galleries | Physiology | Learn | Practise |
| Past-paper blood-film identification image | Physiology / haematology | Learn | Practise, Simulator |
| Topic flashcards | Relevant subject/topic | Practise | Study |
| Topic multiple-choice quizzes | Relevant subject/topic | Practise | Study |
| Mock physiology examination and applied questions | Physiology | Simulator (30 timed stations + 4 untimed applied questions) | Study, Learn |
| Cardiac action potential simulator | Physiology — cardiovascular | Learn | Study |
| ECG simulator | Physiology — cardiovascular | Learn | Practise |
| Pressure-volume loop simulator | Physiology — cardiovascular | Learn | Study |
| Wiggers diagram | Physiology — cardiovascular | Learn | Study |
| Nephron and diuretics simulator | Physiology — renal | Learn | Study |
| RAAS and ADH simulator | Physiology — renal/endocrine | Learn | Study |

## Proposed student journey

A topic should have one consistent landing page with these connected actions:

- **Study:** practical guide and core concepts.
- **Learn:** labelled images, apparatus/specimens, explanations and relevant interactive tools.
- **Practise:** flashcards, topic questions and non-exam identification drills.
- **Simulator:** timed station or examination mode, where suitable.

Not every topic needs all four actions. For example, a topic with no practical station should not show an empty simulator section.

## Navigation rules

- Keep the four journey areas visible at the Practical Prep level.
- Let students enter through either a journey area or a subject.
- Show the same topic identity and progress wherever that topic appears.
- Avoid duplicate copies of questions, images or explanations across the four areas.
- Clearly distinguish casual practice from timed exam simulation.
- Provide a route back to the topic after completing a quiz or station.

## Items requiring detailed inventory before migration

- Exact subject/topic names and grouping in the current data.
- Every guide section and its image references.
- Every question, answer, explanation and image association.
- Flashcard scheduling and remembered-card storage keys.
- Mock-exam station order, scoring and completion behaviour.
- Whether any data is fetched from a backend or exists only in the page.
- Whether there are further practical-related files outside the current repository tree.

## Migration acceptance criteria

- No existing topic, image, question or explanation is silently lost.
- Existing student progress remains readable or is migrated deliberately.
- Every image still matches the correct specimen/apparatus/diagram.
- Timed rounds, scoring and answer feedback behave as before or better.
- The old page remains available until the new version passes regression testing.


## Implemented in the current preview

- Study and topic-based flashcards/quizzes use the extracted 25 topic records.
- Learn renders the 24-slide histology atlas, 21 anatomy stations, 15 apparatus/cell items, four galleries and the past-paper blood-film visual.
- Simulator runs the 30 timed mock stations, four untimed applied questions, 24-item histology steeplechase, 21 anatomy stations and 15 apparatus/cell spotters.
- All 158 extracted JPEG files are accounted for in the visual data and image manifest.
- Six separate physiology simulators remain on-demand links; their source files are not copied into the new preview.
