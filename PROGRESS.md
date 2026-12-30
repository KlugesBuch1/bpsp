# Progress

Read this first, then go on at the first item that is not done.

## Score

| | Start | Now |
|---|--:|--:|
| Own tests | 20 | 29 |
| Hardware tests | 170 of 410 | 172 of 410 |
| Utility | 1 of 28 | 24 of 28 |
| Disc drive | 0 of 6 | 4 of 6 |

Folders not counted yet: power 0 of 6, modules 1 of 13, font 0 of 23, jpeg 0 of 11, video 0 of 38, audio 0 of 79.

## Work

1. Saves: done.
2. Discs: done, but only tried with homebrew on a disc.
3. System calls: next.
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

- Discs are read in pieces of 64 KB, the last 32 of which are kept. The image is opened for each piece, which costs little and lets nothing break if the drive goes away.
- Encrypted modules on a disc are left out, and starting them succeeds. Games carry copies of the firmware's libraries, whose calls bpsp answers itself. A game whose own modules are encrypted stops at calls that are "Not implemented".
- A game starts in disc0:/PSP_GAME/USRDIR. Not checked on a PSP.

## Known problems

- `umd/io` and `umd/raw_access` were recorded with discs that are not in pspautotests.
- ZSO, DAX, JSO and CSO version 2 are refused with a message.

- `utility/savedata/nomemstick` was recorded without a memory stick and cannot match.
- The save dialog shows times in UTC and no pictures.

## To test on Windows

Written on Linux, where there is no window. Please try:

1. Start a homebrew that saves with the system's dialog. The dialog should appear over the picture and follow the buttons.
2. Open an ISO or CSO of a game you own whose EBOOT.BIN is decrypted, by dropping it on bpsp.exe and with the file picker. Then run it from a console and send what it prints: `bpsp game.iso --frames 3600 --screenshot out.ppm`. The lines "Not implemented" say what is missing.
3. Save, close bpsp, start it again and load. The files should be in `%APPDATA%\bpsp\SAVEDATA`.
