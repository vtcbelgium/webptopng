# WebPtoPNG

Convert WebP and AVIF images to PNG or JPG entirely in your browser.

**Live:** [https://webptopng.othrys.be](https://webptopng.othrys.be)

## How it works

WebPtoPNG runs 100% in the browser. Your images are decoded and re-encoded on your device using the Canvas API and WebCodecs where available. Nothing is uploaded to a server, no account is required, and the app does not use tracking cookies.

## Run locally

```bash
npm install
npm run dev
```

Open the URL shown by Vite (typically `http://localhost:5173`). To produce a production build:

```bash
npm run build
npm run preview
```