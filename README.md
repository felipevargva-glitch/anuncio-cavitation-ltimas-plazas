# anuncio-cavitation-ltimas-plazas

BodyShape Wellness (Sliema, Malta): social media content made with Claude Code.

## Contents

- `deliverables/`: finished work
  - `posts_and_stories/`: Cavitation "last spots" and Ear Candle posts and stories
  - `reel_covers/`: covers for the Signature Detox, Jules and Amanda reels
  - `gift_voucher/`: €25 gift voucher (vector print PDFs, JPG previews, HD logos)
  - `christmas_campaign/`: "The Gift of Calm" posts, stories, two carousels, captions and posting plan
  - `videos/`: rendered reels. **Not committed**, because they are too large for git (several are over GitHub's 100 MB limit). They are kept only in the local working copy.
- `source/`: the HTML templates and scripts that produce the deliverables
  - `posts/`: post and story templates
  - `reels/`: reel overlay pages (`reel*.html`), compositing scripts (`compose*.py`), the frame renderer (`render2.js`) and cover pages
  - `video_prep/`: transcription (faster-whisper), colour-grading and caption-removal scripts, plus the transcripts
  - `voucher/`: voucher templates (`v2.html` is the current dark design) and the PDF export scripts
  - `christmas/`: the Christmas posts and stories (`c.html`) and the carousels (`car.html`)

Images are rendered with Playwright/Chromium. Video is composited with Python, OpenCV and ffmpeg.
