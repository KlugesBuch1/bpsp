# Progress

Read this first, then go on at the first item that is not done.

## Score

| | Start | Now |
|---|--:|--:|
| Own tests | 20 | 40 |
| Hardware tests | 170 of 410 | 286 of 410 |
| Utility | 1 of 28 | 24 of 28 |
| Disc drive | 0 of 6 | 4 of 6 |
| Power | 0 of 6 | 6 of 6 |
| Modules | 1 of 13 | 11 of 13 |
| Audio | 0 of 79 | 14 of 79 |

Folders not counted yet: font 0 of 23, jpeg 0 of 11, video 0 of 38.

## Work

1. Saves: done.
2. Discs: done, but only tried with homebrew on a disc.
3. System calls: in progress. Threads, callbacks, timers, pools, file calls, modules, power, display lists, clipping, light and dates are done. What is still printed as "Not implemented" is almost all sound, video, fonts and pictures, which are items 4 and 6.
4. Sound: sceSasCore is done (all 13 of its tests match). Next: MP3 (`sceMp3`), then ATRAC3 and ATRAC3+ (`sceAtrac3plus`, `sceAudiocodec`), then the details of `sceAudio` (audio/sceaudio, blocking, output2).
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

- Times the kernel needs (`SWITCH_US`, `round_wait`, `timer_us` in emu.blood) are measured from what the hardware tests printed, not guessed. The tests pass or fail by a few microseconds, so run all of them after changing one.
- Drawing happens at once, but the program hears of it when the graphics chip would be done. Would change if a game reads back a picture in the middle of a list.
- An asynchronous file call belongs to a kernel thread whose priority decides when it starts, as on a PSP.
- Setting the clock changes what a program is told, not how fast it runs: every instruction counts as one cycle at 222 MHz, which is about what a PSP reaches at 333. Would change if a game runs too slow or too fast by the clock.
- The firmware's libraries (`sceUtilityLoadModule`) are only marked as loaded, since bpsp answers their calls itself.
- Sound effects are mixed as whole numbers in the order the tests show: envelope, then volume, rounded down each time. Between samples it goes in a straight line, which no test measures. Would change if a game sounds dull or harsh.
- `tests/hardware.py` gives the tests in modules, font, jpeg, video and audio a copy of their own folder, because they read files from it. The first 410 run as before.

## Known problems

- `umd/io` and `umd/raw_access` were recorded with discs that are not in pspautotests.
- ZSO, DAX, JSO and CSO version 2 are refused with a message.

- `utility/savedata/nomemstick` was recorded without a memory stick and cannot match.
- The save dialog shows times in UTC and no pictures.
- The rounding modes and status bits of the FPU (`cpu/fpu/rounding`, `roundmode`, `fcr`) are ignored. No game is known to need them.
- `modules/cutrel` wants the test suite's own folder on host0:, and `modules/unresolved` an error for calls that no firmware has. bpsp answers 0 with a warning, because most of what it does not know is real.
- The echo and hall effects of sceSasCore are silent, and its noise is not the PSP's own. Voices made of ATRAC3 are silent too.
- Registers are not overwritten after a system call (`misc/deadbeef`).

## To test on Windows

Written on Linux, where there is no window. The Windows build was only compiled, not run. Please try:

1. Start a homebrew that saves with the system's dialog. The dialog should appear over the picture and follow the buttons.
2. Open an ISO or CSO of a game you own whose EBOOT.BIN is decrypted, by dropping it on bpsp.exe and with the file picker. Then run it from a console and send what it prints: `bpsp game.iso --frames 3600 --screenshot out.ppm`. The lines "Not implemented" say what is missing.
3. Save, close bpsp, start it again and load. The files should be in `%APPDATA%\bpsp\SAVEDATA`.
4. A game that loads parts of itself (`sceKernelLoadModule`) or starts another program (`sceKernelLoadExec`): whether it gets past that point.
5. Sound effects in a real game: whether pitch and volume are right and nothing crackles.
