# Who Wants To Be A Billionaire — local browser game

## Start
Extract the ZIP. On Windows, run START.bat. The built-in Windows PowerShell launcher starts a localhost-only server before opening the browser; Python is not required. Keep the server window open. If startup fails, read the displayed error. Alternatively, if Python 3 is installed, open a terminal in this directory and run `py -3 -m http.server 8004 --bind 127.0.0.1` (or use `python` instead of `py -3`), then open http://localhost:8004 in Chrome or Edge. Use the same browser and address each time to retain progress. No npm install is required. The original UI loads Tailwind, fonts and artwork from the internet; fallback styling is included for unavailable network assets.

## Play
Choose Start new game on Arena. Select A–D and lock your answer. Continue after the reveal. The classic run has 15 questions, 45 seconds per question, and safe tiers at Q5 ($50,000) and Q10 ($5,000,000). Walk away keeps the current prize; wrong answers or timeout return to the last safe tier. All prizes are fictional game points. Fifty-fifty, simulated audience poll and simulated expert are each available once per run. The seven-question speed mode gives 25 seconds per question. Custom questions are practice only.

The local player vault, match history, local rankings, qualifying round, audience practice, solo championship, question editor and local host controls are accessible from the navigation. Original sample telemetry in the secondary screens is design preview, not real data. No online multiplayer, remote host, global rankings, real wagering or purchases are implemented. Host pause is shared in the same browser/origin; avoid running multiple active gameplay tabs at once.

## Files
- index.html — home; play.html — hot seat
- game.js — state, rules and page controllers
- questions.js — 300 sets of 15 questions (4,500 question slots), from a curated pool; correct answer first in each source row, shuffled at runtime
- game.css — interaction styles and basic network fallback
- other HTML pages — secondary modes
- original design directories — supplied source mockups and screenshots
- build.py — initial template extraction script (not required to play)

Validation: JavaScript syntax checked with Node. Browser execution testing was attempted but browser navigation is blocked by the build environment, so full runtime and mobile layout verification remain outstanding.

## Updated lifelines
Audience Poll automatically generates simulated percentages totaling 100, with the correct option always strictly highest. Eliminated options receive zero. The animated chart remains. Ask the Expert is a simulated call from Daredevil with optional browser speech, automatic correct advice or elimination of two incorrect visible options when available. Both lifelines pause the question timer and are consumed on activation. No real callers or voters are represented. Actual player records remain local and are not fabricated. Port 8004 is unchanged.

## CR7 and audio update
Phone a Friend is a simulated caller named CR7, using a generic browser voice, not the real person. Outcomes: 50% correct, 10% eliminate two incorrect options, 5% eliminate one, 25% unknown, 10% incorrect. If 50:50 makes two eliminations impossible, that outcome becomes a one-option elimination. Four locally bundled WAV cues play at game start, correct answer, incorrect answer/timeout and the final jackpot answer. Browser autoplay policy may delay the start cue until the first interaction. Audio FX toggle controls the cues. The start, correct and wrong cues are extracted from the user-supplied recordings, with leading and trailing silence trimmed. The existing victory cue is unchanged. The next-question recording is excluded.

Completed matches automatically credit the local vault before navigation. Result buttons retry settlement safely without duplicate credits.

## Rebuilt world current affairs, GK and riddles bank (25 November 2026)
- The previous built-in question bank was replaced. There are 300 distinct sets of 15 questions, giving 4,500 question slots, built from 407 distinct prompts (295 general knowledge, 69 dated current affairs, 43 riddles). Questions recur across different sets, never within a set. This is not 4,500 unique questions.
- Each classic set contains 11 GK questions, 2 current-affairs questions and 2 riddles; no more than one science question as classified in the source metadata. There are five estimated difficulty bands, with three questions per band. No calculations, formal logic exercises or first-letter hints.
- New classic and championship matches pick a complete set at random. Speed mode uses the first seven questions, and answer options are shuffled at runtime. The audience practice bank is deduplicated. Saved matches already in progress retain their old questions until a new match is started; custom questions, vault and match history are preserved.
- The current-affairs questions are based on dated 2025–2026 events verified against sources such as FIFA, ICC, NASA, UN, ECB, UNESCO, the Booker Prizes and others. Per-question source links, categories and difficulty levels are stored in question_pool.json. The general-knowledge and riddle entries are authored from general knowledge and are not individually externally fact-checked. Difficulty is subjective.
- curate_questions.py rebuilds the shipped question sets offline using the included authored pool. It is not required to play.

## Opening video and music transitions
Every new match plays the supplied 10.68-second opening MP4 (media/intro.mp4), using its embedded audio instead of the old start.wav cue. The clip fills the browser viewport without cropping. Question, controls and countdown remain locked until the actual video ended event. Resume after a completed intro does not replay the movie. Audio FX off mutes the movie but does not skip it. If autoplay is blocked, select Play intro to start the movie with audio; if the file fails to play, a recovery button lets the player continue. The correct-answer and victory audio transitions retain their previous behavior. Existing local player data is retained on the same browser and origin.
