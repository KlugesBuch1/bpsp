# Progress

Read this first, then go on at the first item that is not done.

## Score

| | Start | Now |
|---|--:|--:|
| Own tests | 20 | 26 |
| Hardware tests | 170 of 410 | 171 of 410 |
| Utility | 1 of 28 | 24 of 28 |

Folders not counted yet: umd 0 of 6, power 0 of 6, modules 1 of 13, font 0 of 23, jpeg 0 of 11, video 0 of 38, audio 0 of 79.

## Work

1. Saves: done.
2. Discs: next.
3. System calls
4. Sound
5. Speed
6. Video and system screens
7. GPU renderer
8. Extras

## Decisions

- Saves are kept unencrypted, since the keys are Sony's. A file whose hash in PARAM.SFO is set comes from a PSP and is reported as damaged instead of being misread.
- Saves live in `%APPDATA%\bpsp\SAVEDATA`, not next to the program: a game's folder can be read-only or a disc image. Without a window they are only kept with `--saves`, so that tests never touch real ones.
- Files are written under another name, flushed and renamed. Killing bpsp 60 times while it saved left no damaged file. PARAM.SFO goes last.
- Dialogs open after 30 ms instead of a PSP's 650 ms, to not make people wait. `utility/msgdialog/dialog` and `workshare` measure that time and stay different. Would change if a game depends on it.
- Calls on files take at least 0.2 ms and let other threads run, as on a PSP. Faster than a memory stick on purpose.
- The dialogs' font is DejaVu Sans, drawn ahead of time for western letters only. Would change with sceLibFont, which needs a real font anyway.

## Known problems

- `utility/savedata/nomemstick` was recorded without a memory stick and cannot match.
- The save dialog shows times in UTC and no pictures.

## To test on Windows

Written on Linux, where there is no window. Please try:

1. Start a homebrew that saves with the system's dialog. The dialog should appear over the picture and follow the buttons.
2. Save, close bpsp, start it again and load. The files should be in `%APPDATA%\bpsp\SAVEDATA`.
