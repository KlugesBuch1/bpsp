# bpsp

Plays PSP homebrew on Windows. Written in [Blood](https://blood-lang.org).

It emulates the PSP's processor, vector unit and graphics chip and answers the calls programs make to Sony's firmware itself, so it needs no firmware files. No code comes from other emulators.

Programs are translated to x86-64 machine code as they run, and pixels are drawn eight at a time.

Early work: homebrew and demos run, games from a store or a disc don't.

## Use

Drop an `EBOOT.PBP` on `bpsp.exe`, or start it and choose one. The program sees the files in its folder and saves there.

| PSP | Keyboard | Game pad |
|---|---|---|
| Directions | arrow keys | directions |
| Stick | I J K L | left stick |
| Cross, circle, square, triangle | Z, X, A, S | A, B, X, Y |
| L, R | Q, W | shoulders or triggers |
| Start, select | Space, V | menu, view |

Hold Tab to go faster.

Without a window, for tests:

```
bpsp EBOOT.PBP --frames 600 --screenshot out.ppm
```

It prints what the program prints. `--buttons 4000` holds buttons down and `--root folder` gives the program the files in a folder.

## How close it is

[pspautotests](https://github.com/hrydgard/pspautotests) are small programs with what they printed on a real PSP. `tests/hardware.py` runs those for the parts bpsp has and counts the ones that print the same to the letter:

| | the same | programs |
|---|---|---|
| Processor & vector unit | 28 | 56 |
| Threads & waiting | 83 | 165 |
| Graphics | 45 | 116 |
| Everything else | 14 | 73 |

Many of the others differ in a few lines, often about timing or errors no program makes. The graphics samples of the [PSPSDK](https://github.com/pspdev/pspsdk) look right to the eye, except `font`, which needs Sony's fonts. So do the demo [Suicide Barbie](https://github.com/theblacklotus/suicide-barbie) and [Apollo Save Tool](https://github.com/bucanero/apollo-psp).

## Limits

- Encrypted programs don't open. That is everything from a store or a disc, and disc images.
- No video, no ATRAC3 or MP3 through the firmware, no network, no Sony fonts. Message, save and keyboard dialogs close at once.
- The graphics chip is drawn on one processor core. Very full scenes run below full speed.
- Files are kept in memory while a program runs, at most 512 MB per folder.
- The PSP's clock shows UTC.
- The processor must be x86-64 with AVX2.

## Build

Needs Blood 0.0.25, Clang, lld and the Visual Studio Build Tools, see Blood's [Windows guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md).

```
blood build -o bpsp.exe
blood test
python tests/hardware.py
```

On Linux it builds too, without the window.

## License

[MIT](LICENSE)

`tests/hardware.py` downloads pspautotests, which have no license of their own yet. They are not part of bpsp, so don't put them in the repository.

PSP is a trademark of Sony. bpsp has nothing to do with Sony.
