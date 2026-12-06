# Depeche Mode Radio 🎵

24/7 Depeche Mode radio in the browser. Plays the live **80s80s Depeche Mode** stream (80s80s.de) and lists the classic albums — every song opens on YouTube.

## Run

No backend or MongoDB needed.

```bash
cd frontend
yarn install
yarn start      # http://localhost:3000
```

Static build (GitHub Pages, Nova Studio, any static host):

```bash
cd frontend
yarn build      # output: frontend/build/
```

## Notes

- The stream comes from 80s80s (Regiocast, Germany); the app tries MP3 192 kbps first and falls back to AAC 64 kbps.
- The current track cannot be shown: the stream does not expose it to browsers.
- `backend/` (FastAPI + MongoDB) is the old demo and is no longer used.
