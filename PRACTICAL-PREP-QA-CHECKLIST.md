# Practical Prep preview QA checklist

Branch: `practical-prep-redesign`

## Verified by source and static checks

- [x] 25 topic records, 79 lesson sections and 224 question/answer pairs are present.
- [x] Eight topic lesson image associations are preserved.
- [x] 158 extracted JPEG files are present.
- [x] All 158 visual-data image references resolve to an asset file.
- [x] Histology atlas: 24 entries with two views each.
- [x] Anatomy: 21 stations with two prompts, two answers and notes.
- [x] Apparatus/cell spotter: 15 items.
- [x] Four visual galleries: 48 entries using 55 images.
- [x] Mock physiology exam: 30 timed stations and 4 untimed applied questions.
- [x] Six standalone physiology tools remain linked rather than duplicated.
- [x] Existing `localStorage.pp` and `localStorage.ppTheme` keys remain in use.
- [x] Preview JavaScript compiles without syntax errors.
- [x] Main `index.html`, existing Practical Prep page, CNAME and six standalone simulator files have identical Git blob hashes on `main` and the redesign branch.

## Browser QA still required

- [ ] Open the preview through a local HTTP server or a safe branch preview.
- [ ] Check layout at narrow mobile, standard mobile, tablet and desktop widths.
- [ ] Check keyboard navigation, focus visibility and answer disclosure controls.
- [ ] Verify every image loads and is paired with the correct label/question.
- [ ] Verify each 60-second timer, automatic answer reveal, manual reveal and next-station action.
- [ ] Verify round completion and restart for all four timed rounds.
- [ ] Verify the four untimed applied questions.
- [ ] Verify flashcard progress survives reload and remains compatible with existing stored values.
- [ ] Verify the two-day recall interval and the “Not yet” queue.
- [ ] Verify dark/light theme persistence.
- [ ] Check browser console/network errors and loading performance on mobile data.
- [ ] Review image compression output before replacing original JPEGs.

## Release gate

Do not merge this branch into the GitHub Pages publishing branch until browser QA passes and the owner has reviewed the preview. The live site has not been changed by this work.
