<h1><img src="art/logo.svg" alt="bpsp" width="240"></h1>

A PSP emulator for Windows, written in [Blood](https://blood-lang.org).

- Plays homebrew and demos. Opens disc images whose program is already decrypted, but no commercial game has been tried yet.
- Needs no firmware files: it answers the calls programs make to Sony's firmware itself.
- Translates programs to x86-64 machine code as they run and draws eight pixels at a time.
- Written from scratch, with no code from other emulators.

![Five graphics samples of the PSPSDK running in bpsp](art/demo.gif)

## Use

Drop an `EBOOT.PBP` or a disc image on `bpsp.exe`, or start it and choose one. A homebrew program sees the files in its folder and saves there.

Disc images can be ISO or CSO. bpsp reads them bit by bit, so their size doesn't matter. Their `EBOOT.BIN` has to be decrypted: bpsp has none of Sony's keys.

| PSP | Keyboard | Game pad |
|---|---|---|
| Directions | arrow keys | directions |
| Stick | I J K L | left stick |
| Cross, circle, square, triangle | Z, X, A, S | A, B, X, Y |
| L, R | Q, W | shoulders or triggers |
| Start, select | Space, V | menu, view |

Hold Tab to go faster.

Games save to `%APPDATA%\bpsp\SAVEDATA`, or to the folder after `--saves`. The saves of a PSP are encrypted, so they don't open here, and these don't open on a PSP.

Without a window, for tests:

```
bpsp EBOOT.PBP --frames 600 --screenshot out.ppm
```

It prints what the program prints. `--buttons 4000` holds buttons down and `--root folder` gives the program the files in a folder, `--disc image` puts a disc in the drive. Without a window saves are only kept with `--saves folder`.

## How fast it is

The time bpsp needs for what a PSP does in a sixtieth of a second (16.7 ms):

| Program | What it draws | Time | Speed of a PSP | |
|---|---|--:|--:|:--|
| Cube | one textured cube | 0.9 ms | **18.7x** | `███████████████████` |
| Suicide Barbie | a full demo | 1.8 ms | **9.3x** | `█████████` |
| Lights | a model under four lights | 5.2 ms | **3.2x** | `███` |
| Blit | full-screen pictures, over and over | 5.8 ms | **2.9x** | `███` |
| Speed | full-screen pictures, to time the memory | 6.4 ms | **2.6x** | `███` |
| Morphskin | a model that bends and changes shape | 8.4 ms | **2.0x** | `██` |
| Splinesurface | a finely divided curved surface | 16.8 ms | **1.0x** | `█` |

The processor alone runs a short loop **28x** as fast as a PSP at 222 MHz.

Processor time on one core of a 2.3 GHz Xeon server, without a window. How long the PSP's graphics chip takes is an estimate. Suicide Barbie is a demo, the others are samples of the PSPSDK.

## How close it is

[pspautotests](https://github.com/hrydgard/pspautotests) are small programs with what they printed on a real PSP. This many print exactly the same in bpsp:

| Part | Same as a PSP | | |
|---|--:|--:|:--|
| Processor & vector unit | 33 of 56 | 58% | `███████████░░░░░░░░░` |
| Threads & waiting | 139 of 165 | 84% | `████████████████░░░░` |
| Graphics | 68 of 116 | 58% | `███████████░░░░░░░░░` |
| Everything else | 46 of 73 | 63% | `████████████░░░░░░░░` |
| **Together** | 286 of 410 | 69% | `█████████████░░░░░░░` |

Five parts count on their own: the system's dialogs and saves with 24 of 28, the disc drive with 4 of 6 (the other two need discs that don't come with the tests), power with 6 of 6, programs that load others with 11 of 13 and sound with 14 of 79 (sound effects are right in all 13 of theirs, music in ATRAC3 and MP3 is missing).

Many of the others differ in a few lines, often about timing or rare errors.

The demo [Suicide Barbie](https://github.com/theblacklotus/suicide-barbie), [Apollo Save Tool](https://github.com/bucanero/apollo-psp) and the graphics samples of the [PSPSDK](https://github.com/pspdev/pspsdk) look right, except `font`, which needs Sony's fonts.

## Limits

- Encrypted programs don't open.
- No video, no ATRAC3 or MP3 through the firmware, no network, no Sony fonts. The keyboard dialog closes at once, and dialogs show only western letters.
- The graphics chip is drawn on one processor core. Very full scenes run below full speed.
- Files are kept in memory while a program runs, at most 512 MB per folder. Disc images are not.
- The PSP's clock shows UTC.
- The processor must be x86-64 with AVX2.

## Build

Needs Blood 0.0.25, Clang, lld and the Visual Studio Build Tools, see Blood's [Windows guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md).

```
blood build -o bpsp.exe
blood test
python tests/hardware.py
```

The last one downloads pspautotests and compares bpsp with a real PSP.

On Linux it builds too, without the window.

## License

[MIT](LICENSE)

PSP is a trademark of Sony. bpsp has nothing to do with Sony.
