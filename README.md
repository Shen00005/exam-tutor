# Exam Tutor

A page that corrects a past exam out loud, like a teacher.

- **Left:** the real exam. It scrolls to each value and circles it in red as it is mentioned.
- **Right:** a lined paper where the answers are written in French while a voice explains them in English.
- **Bottom:** a box to ask questions.

The exam included is the ENSIAS data analysis exam 2024-2025 (regression, AFC, ACP). The corrections are not official.

## Run it

```
pip install -r requirements.txt
python server.py
```

Open http://localhost:8791 and press Play. The first start downloads the Kokoro voice model, and the voice lines are made on your computer, so the first ones take a moment.

## Asking questions

Questions typed on the page wait on the server until something answers them. Claude Code does this: `python wait_question.py N` prints question number N (counting from 0) once it is asked, and the answer is sent as a POST to `/reply`:

```json
{"steps": [{"say": "Look at the F value.", "write": "F = 197.87", "marks": [["F value", 5, 299, "197.87", "o", 0]]}]}
```

Without it, the lesson still works but questions get no answer.

## Files

| File | What it holds |
| --- | --- |
| `lesson.py` | The questions, what is said and what is written |
| `marks.py` | Where the red pen goes on the exam |
| `server.py` | The local server and the voice |
| `index.html` | The page |
| `exam.pdf` | The exam |

For another exam, replace `exam.pdf` and rewrite `lesson.py` and `marks.py`.
