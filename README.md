# Photo Printer Daemon

Prints 24 JPEG images to a network printer (one per hour, in natural filename order), plus a daily special image at 23:58.

## Requirements & Setup

- Python 3, CUPS (`lpr`), and network printer already configured.
- Folder with **exactly 24 JPEG files** (`.jpg`/`.jpeg`), sorted by natural filename order.
- Daily special image file (see `WELCOME_IMAGE`), located in the same directory as the script.
- Edit these variables at the top of `print_photos_daemon.py`:
  - `PHOTOS_FOLDER`: path to hour-cycle image folder
  - `WELCOME_IMAGE`: special image to print at 23:58
  - `PRINTER_NAME`: your printer name for `lpr`

## Usage

1. Place the script and the special image together.
2. Set `PHOTOS_FOLDER`, `WELCOME_IMAGE`, and `PRINTER_NAME` as needed.
3. Run:
   ```
   python3 print_photos_daemon.py
   ```

## Example Output

```
$ python3 print_photos_daemon.py 
[2025-09-06 23:56:12] Starting photo print daemon with folder: 24-piece-sequence and welcome image: welcome-to-the-machine.jpg
[2025-09-06 23:56:12] Using printer: TS9500
[2025-09-06 23:56:12] Press Ctrl+C to stop the program at any time.
[2025-09-06 23:56:12] Printing plan for the next 24 hours:
[2025-09-06 23:56:12] Each photo below will be printed in sorted order at the top of the corresponding hour:
	Hour 01:00 -> 24-piece-sequence/1. The Metamorphosis – Franz Kafka.jpeg
	Hour 02:00 -> 24-piece-sequence/2. Little Red Riding Hood – Charles Perrault.jpeg
	Hour 03:00 -> 24-piece-sequence/3. The Frog King.jpeg
	Hour 04:00 -> 24-piece-sequence/4. The Story of the Corn.jpeg
	Hour 05:00 -> 24-piece-sequence/5. The Rainbow Serpent.jpeg
	Hour 06:00 -> 24-piece-sequence/6. There’s no place like home (x3) – Wizard of Oz.jpeg
	Hour 07:00 -> 24-piece-sequence/7. To be or not to be – Shakespeare.jpeg
	Hour 08:00 -> 24-piece-sequence/8. Life must be understood backward - Soren Kierkegaard.jpeg
	Hour 09:00 -> 24-piece-sequence/9. But it must be lived forward - Soren Kierkegaard.jpeg
	Hour 10:00 -> 24-piece-sequence/10. Time is the substance I am made of. - Jorge Luis Borges.jpeg
	Hour 11:00 -> 24-piece-sequence/11. Not all who wander are lost – J.R.R. Tolkien.jpeg
	Hour 12:00 -> 24-piece-sequence/12. What we do in life echoes an eternity – Gladiator.jpeg
	Hour 13:00 -> 24-piece-sequence/13. The desert of the real itself - Baudrillard.jpeg
	Hour 14:00 -> 24-piece-sequence/14. Simulacra and Simulation - Baudrillard.jpeg
	Hour 15:00 -> 24-piece-sequence/15. We are haunted by futures (that failed to arrive) - Mark Fisher.jpeg
	Hour 16:00 -> 24-piece-sequence/16. We are trapped in a moment (that doesn't believe in itself) - Mark Fisher.jpeg
	Hour 17:00 -> 24-piece-sequence/17. The past keeps returning (because we can't imagine a future) - Mark Fisher.jpeg
	Hour 18:00 -> 24-piece-sequence/18. Do androids dream of electric sheep – Philip K Dick.jpeg
	Hour 19:00 -> 24-piece-sequence/19. Do not go gentle into that good night – Dylan Thomas.jpeg
	Hour 20:00 -> 24-piece-sequence/20. Quite an experience to live in fear isn’t it – Roy Batty’s final monologue.jpeg
	Hour 21:00 -> 24-piece-sequence/21. There is no such thing as silence - John Cage.jpeg
	Hour 22:00 -> 24-piece-sequence/22. Hello darkness my old friend – Paul Simon.jpeg
	Hour 23:00 -> 24-piece-sequence/23. Hallelujah – Leonard Cohen.jpeg
	Hour 24:00 -> 24-piece-sequence/24. We are all made of stars – Carl Sagan.jpeg
[2025-09-06 23:56:12] The welcome photo will be printed at 23:58:
	Hour 23:58 -> welcome-to-the-machine.jpg
[2025-09-06 23:56:12] Waiting for next print at 00:00. Time left: 3 min 47 sec.
[2025-09-06 23:57:00] Waiting for next print at 00:00. Time left: 2 min 59 sec.
[2025-09-06 23:58:00] Printing special 'welcome-to-the-machine.jpg' for 23:58
[2025-09-06 23:58:00] Printed welcome-to-the-machine.jpg to TS9500
[2025-09-06 23:58:00] Waiting for next print at 00:00. Time left: 1 min 59 sec.
[2025-09-06 23:59:00] Waiting for next print at 00:00. Time left: 0 min 59 sec.
[2025-09-07 00:00:00] Printing file #24: 24. We are all made of stars – Carl Sagan.jpeg
[2025-09-07 00:00:00] Printed 24-piece-sequence/24. We are all made of stars – Carl Sagan.jpeg to TS9500
[2025-09-07 00:01:00] Waiting for next print at 01:00. Time left: 58 min 59 sec.
[2025-09-07 00:02:00] Waiting for next print at 01:00. Time left: 57 min 59 sec.
^C[2025-09-07 00:02:04] Stopping photo print daemon due to user interrupt (Ctrl+C). Hasta la vista, baby!
```

## Notes
- The script waits for exactly 24 JPEG files before starting its print cycle.
- To stop, use **Ctrl+C**.

