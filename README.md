<div align="center">
  <a href="https://russm.vercel.app"><img src="assets/header.svg" width="100%" alt="Russell Magdaong (RUSSM): a pixel-art street in a made-up Manila at night, with six neon shop signs and pixel-me standing by a jeepney. I build games that teach things." /></a>
  <br /><br />
  <a href="https://russm.vercel.app"><img src="assets/btn-portfolio.svg" height="48" alt="Walk the street: my portfolio" /></a>&nbsp;
  <a href="mailto:russelldizonmagdaong@gmail.com"><img src="assets/btn-email.svg" height="48" alt="Email" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/russell-magdaong/"><img src="assets/btn-linkedin.svg" height="48" alt="LinkedIn" /></a>&nbsp;
  <a href="https://www.facebook.com/russssm"><img src="assets/btn-facebook.svg" height="48" alt="Facebook" /></a>
</div>

<br />

<h2><img src="assets/sign-school.svg" height="56" alt="About me" /></h2>

I'm a 4th-year BS Computer Science student at FEU Tech, specializing in Software Engineering, and a DOST-SEI scholar from the Philippines. Most of what I build ends up being a game that teaches something: math, programming, or whatever I was struggling to learn at the time.

I like the part of a project where the "fun" layer and the "is this actually correct" layer have to meet. In practice that means a lot of Godot on the front and a lot of plain, deterministic code behind it.

Away from that, I edit videos, play games and make music, and I take part in CTFs and hackathons.

| | |
| --- | --- |
| **School** | FEU Tech, 4th year, BS Computer Science (Software Engineering) |
| **Thesis** | ODIN, defended |
| **Now building** | NOVA, a voice assistant |
| **Open to** | Software engineering and game dev internships |

<h2><img src="assets/sign-arcade.svg" height="56" alt="Projects" /></h2>

My portfolio is itself a game: a pixel street you can walk, with these four in its arcade. If you'd rather skim, it has a text version too.

### ODIN

<a href="https://insomnicode-odin.vercel.app"><img src="assets/screen-odin.png" align="right" width="46%" alt="ODIN's battle screen, with a code editor next to the player character" /></a>

**A tutoring system disguised as a dungeon crawler.**<br />
<sub>Undergraduate thesis · defended 2026 · team of four</sub>

ODIN is my undergraduate thesis, built with three teammates as InsomniCode. It teaches C# arrays through a pixel-art RPG: you walk a dungeon, run into an enemy, and win the fight by writing real code in an in-game editor.

What happens after you hit submit is the interesting part. The game records how you typed (pauses, bursts, how much you changed between attempts) and sends it with your code to an ASP.NET Core backend. Roslyn reads the code to find the exact misconception, such as an off-by-one loop bound, and Bayesian Knowledge Tracing estimates how well you know each skill. The typing data tells a student who is thinking apart from one who is guessing or stuck, and the hint you get depends on which one you are. I presented the paper at the FEU Tech Research Colloquium 2026.

<img src="assets/stack-odin.svg" height="36" alt="Built with Godot 4, GDScript, ASP.NET Core 8, PostgreSQL, React" />

<a href="https://insomnicode-odin.vercel.app"><img src="assets/btn-play.svg" height="40" alt="Play ODIN" /></a>&nbsp; <a href="https://github.com/russellmagdaong/odin-game"><img src="assets/btn-source.svg" height="40" alt="ODIN game client source" /></a>

<br clear="both" />

### TAKO

<a href="https://github.com/russellmagdaong/tako-game"><img src="assets/screen-tako.png" align="right" width="46%" alt="TAKO's opening area, a pixel-art billiard hall" /></a>

**A math RPG for students without reliable internet.**<br />
<sub>Android game · Grades 7 to 10 · English or Filipino</sub>

TAKO is built around the DepEd curriculum. It is made for students who can't count on the internet, so everything runs from a local SQLite database and syncs to Supabase only when a connection shows up.

Gemini writes the questions and the feedback, but it never grades anything. Ordinary code checks the answers, and it knows that `1/2`, `0.5` and `2/4` are the same number. A wrong answer is matched to a known mistake before the AI is asked to explain it, and if the AI can't be reached, the game falls back to templates and keeps going.

<img src="assets/stack-tako.svg" height="36" alt="Built with Godot 4, GDScript, SQLite, Supabase, Gemini 2.5 Flash" />

<a href="https://github.com/russellmagdaong/tako-game"><img src="assets/btn-source.svg" height="40" alt="TAKO source" /></a>

<br clear="both" />

### Algebrawl

<a href="https://algebrawl.vercel.app"><img src="assets/screen-algebrawl.png" align="right" width="46%" alt="Algebrawl's title screen" /></a>

**Turn-based fights against famous mathematicians.**<br />
<sub>Web game · started as a Java class project</sub>

You battle Gauss, Newton and Fibonacci, and every attack is a problem you have to solve. KaTeX renders the math, and the Web Audio API makes the sound effects on the fly.

It started as a Java Swing project for a college class. I later ported it to the web so anyone can play it in a browser without installing anything. The original Java version is still in the repo.

<img src="assets/stack-algebrawl.svg" height="36" alt="Built with React 19, TypeScript, Vite, Tailwind CSS, KaTeX" />

<a href="https://algebrawl.vercel.app"><img src="assets/btn-play.svg" height="40" alt="Play Algebrawl" /></a>&nbsp; <a href="https://github.com/russellmagdaong/algebrawl"><img src="assets/btn-source.svg" height="40" alt="Algebrawl source" /></a>

<br clear="both" />

### NOVA <sub>now building</sub>

<a href="https://github.com/russellmagdaong/nova-voice-assistant"><img src="assets/screen-nova.png" align="right" width="46%" alt="NOVA's six pixel-art mascots (a cat, a robot, a fox, a frog, a ghost and an axolotl) in every state" /></a>

**A "Hey Nova" voice assistant for Windows that answers with Claude.**<br />
<sub>Personal project · started November 2026</sub>

Say "Hey Nova" and ask anything. NOVA answers out loud, using Claude through the signed-in Claude Code CLI, so it needs no API key. It lives at the bottom of the screen as a pixel-art mascot that peeks up from the edge and pops up with a card when you talk to it. The wake word runs offline with Vosk, Whisper turns speech into text, and Kokoro speaks the answer on the GPU in under a second.

The part I spent the most time on is what it can't do. Claude gets a short list of tools and nothing else: no shell, no files and no settings. Every input is checked, and apps only open if you ticked them yourself.

<img src="assets/stack-nova.svg" height="36" alt="Built with Python, PySide6, Claude Code CLI, faster-whisper, Vosk, Kokoro TTS" />

<a href="https://github.com/russellmagdaong/nova-voice-assistant"><img src="assets/btn-source.svg" height="40" alt="NOVA source" /></a>

<br clear="both" />

<h2><img src="assets/sign-store.svg" height="56" alt="Tools" /></h2>

<img src="assets/tools.svg" width="100%" alt="Games: Godot 4, GDScript. Web: TypeScript, React, Vite, Tailwind CSS. Backend and data: C#, ASP.NET Core, PostgreSQL, SQLite, Supabase. Also comfortable in: Java, Python, C++." />

<h2><img src="assets/sign-trophy-shop.svg" height="56" alt="Awards" /></h2>

<img src="assets/awards.svg" width="100%" alt="1st Runner-Up, GCash ImaGnation 2026. 2nd Runner-Up, ACM TechSprint 2026. Dean's Lister, FEU Tech, 2025 to 2026. 6th Runner-Up, ARTwakening 2024. PMI Project Management Ready, Project Management Institute, 2026. IT Specialist: Python, Certiport, 2025. Presented the ODIN paper, FEU Tech Research Colloquium 2026. DOST-SEI Scholar." />

<details>
<summary><b>CTFs, certificates and organizations</b></summary>
<br />

**CTFs**
- BrunnerCTF 2026: 363rd of 1,103 teams, as Billiard Boys
- boroCTF 2026: rank 121, open division
- VishwaCTF 2026: participant
- V1T CTF 2025: rank 240
- DEADFACE CTF 2025: competitor badge
- Trend University Capture the Flag: preliminary round, 2025

**Academic**
- Dean's Bronze Certificate, FEU Institute of Technology: 2nd term S.Y. 2025-2026 and 2nd term S.Y. 2024-2025
- Dean's Silver Certificate, FEU Institute of Technology: 3rd term S.Y. 2024-2025

**Organizations**
- Social Media Manager, iTamaraws Esports Club (2024 – 2026)
- External Communications, ACM Student Chapter (2024 – 2025)
- Member, ACM, JPCS and SAGE (2023 – 2026)

</details>

<h2><img src="assets/sign-post-office.svg" height="56" alt="Contact" /></h2>

Want to talk games, code, or a project? Say hi.

<p>
  <a href="mailto:russelldizonmagdaong@gmail.com"><img src="assets/btn-email.svg" height="48" alt="Email" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/russell-magdaong/"><img src="assets/btn-linkedin.svg" height="48" alt="LinkedIn" /></a>&nbsp;
  <a href="https://www.facebook.com/russssm"><img src="assets/btn-facebook.svg" height="48" alt="Facebook" /></a>
</p>

<br />

<div align="center">
  <img src="assets/postmark.svg" height="34" alt="Sent from a made-up Manila" />
  <br />
  <sub>The street, shops and pixel-me are from <a href="https://russm.vercel.app">my portfolio</a>, drawn in Aseprite. Pixel font: Jersey 10 (SIL Open Font License).</sub>
</div>
