# Personal Homepage Images

Vite publishes this directory at `/images/`. Keep filenames and extensions case-sensitive and commit each image with the content that references it.

- Profile photo: `sml.jpg`, referenced by `src/content/profile.html`.
- Publication thumbnails: set `image` in `src/content/publications.js`, e.g. `./images/evogui_method.png`.
- Gallery: add photos under `photography/` and append `{ file: 'path/inside/photography.jpg', alt: 'Description' }` to `photos` in `src/content/photography.js`. Run `python3 scripts/photo-previews.py` from the repository root to generate WebP previews and layout dimensions.

## Image Specifications:

- Profile photo (sml.jpg): Square format, recommended 400x400px or higher
- Project thumbnails: Landscape format, recommended 800x600px or similar aspect ratio
- All images should be web-optimized (compressed for fast loading)

## Preview

Run `npm run build` followed by `npm run preview` from the repository root. Check the gallery thumbnails and full-size photos.
