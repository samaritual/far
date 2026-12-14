# Future Ancestors Radio

**FAR** is a way of thinking together through sound, by Samar Younes ([SAMARITUAL](https://www.samaritual.com) · Quantum Craft™ Institute). Each session, called **Resonance**, pairs two cities. One voice calls, another answers, and each answer changes the conditions of the next, the way Levantine zajal and the hip hop cypher do. What a session leaves behind grows into a Future Ancestors artifact.

Live at **[far.samaritual.com](https://far.samaritual.com)**

## Resonance 001 · Brooklyn ↔ Beirut

[far.samaritual.com/resonance-001](https://far.samaritual.com/resonance-001/)

On 19 April 2026, while Lebanon was again under bombardment, Samar played Brooklyn and Beirut to each other for 82 minutes on Zoom: songs, street recordings, church bells, a call to prayer, drones overhead. Participants listening from Madrid, Austin, Germantown, Toronto and Brooklyn answered with a word, a gesture, a texture of either city held behind them on screen, or by staying present. Every ticket went to Egna Legna, a migrant-led organisation working with domestic workers in Lebanon.

Afterwards the session was broken open and recomposed:

- **44 sounds became stones.** Each is shaped by its own loudness curve and wears one of the 48 surfaces Samar photographed in Brooklyn and Beirut and gave to the room before the session.
- **95 answers became moons**, in the colour of the person who sent them. Every stone leans toward whoever answered it.
- **The captioning software's mishearings** (it wrote Portuguese, Ukrainian and Chinese in a room that spoke English and Arabic) became blue cages around the sounds it misheard.
- **The two cities** hold their sounds on either side and breathe in turn. The session's waveform hangs around the world as a horizon of dust.
- **Sound** comes only from the session: Samar's field recordings and voice, the horns, her own zajal mix, and the first breath of each song, slowed down. The songs themselves play through Spotify.
- Everything gathers over the head of a Future Ancestor who inherits what the room heard.

## How it was made

The Zoom recording, chat and transcript were read as material. `tools/make_data.py` aligns the chat with the audio, cuts the session into its 44 sounds, measures each one's loudness and texture, and records who answered what and when. `tools/build_site.py` assembles the page from `tools/template.html` (three.js) and writes the sounds, textures and portrait loop to `resonance-001/assets/`.

The code was written with Claude (Anthropic) as an AI-assisted making process, directed by Samar Younes. The aesthetic, the protocol, the session and the authorship are hers. Participants appear by first name only; the room copy at `resonance-001/room/` is for them.

## Credits

Concept, session, sound selection, textures, direction: Samar Younes
Participants: Soha, Mira, Nancy, Akash, Daniela. Gave without attending: Angel, Mariam, Caitlin, Rumi, Fabio, Keely, Chloé
Songs are credited inside the piece and link to Spotify. They belong to their artists.

© 2026 Samar Younes / SAMARITUAL. All rights reserved.
