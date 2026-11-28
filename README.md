# Movie Recommendation System

**CodSoft AI Internship — Recommendation System task**

## Overview
This beginner-friendly program recommends movies based on genres the user likes. It uses **content-based filtering**: it compares the user's preferred genres with each movie's genres and ranks movies by similarity.

## Requirements
- Python 3
- No external libraries required

## Run
Open a terminal in this folder and run:

```bash
python recommendation_system.py
```

Enter genres separated by commas, for example:

```text
action, sci-fi
```

## How it works
1. Each movie is represented by a set of genres.
2. The program converts the user's preferences into a set.
3. It calculates Jaccard similarity:

`similarity = number of shared genres / number of genres in either set`

4. Movies with a higher score are shown first.

## Project files
- `recommendation_system.py` — recommendation program
- `test_recommendation_system.py` — automated tests
- `DEMO_VIDEO_SCRIPT.md` — suggested demo narration

## Limitations and future improvements
The sample movie list is small and manually written. A larger real-world catalogue, user ratings, collaborative filtering, and a graphical interface could improve the system.
