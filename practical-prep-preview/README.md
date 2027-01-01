# Practical Prep preview

This folder contains the static redesign preview. It is intentionally separate from the existing production page.

## Preview locally

The preview fetches structured JSON and image assets, so open it through a local HTTP server rather than by double-clicking the HTML file.

From the repository root, after checking out `practical-prep-redesign`:

```bash
python3 -m http.server 8000
```

Then open:

```
http://localhost:8000/practical-prep-preview/
```

## What is included

- Study: the extracted Physiology and Biochemistry topic guides and topic questions.
- Learn: histology, anatomy, apparatus/cell images, visual galleries and a past-paper blood-film image.
- Practise: flashcards and topic quizzes.
- Simulator: timed mock physiology stations, histology steeplechase, anatomy stations and apparatus/cell spotters, plus untimed applied mock questions.

The six existing standalone physiology simulators are linked from Learn.

## Safety

This is a preview only. It does not replace the current Practical Prep page, change the main application entry point or deploy to the live GitHub Pages site. The current source page remains available and unchanged.
