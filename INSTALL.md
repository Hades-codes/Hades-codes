# HADES GitHub profile starter — installation

## 1. Confirm/create the special profile repository

GitHub displays a profile README when a **public** repository named exactly `Hades-codes` (your username) contains a non-empty `README.md` in its root.

- Open https://github.com/new
- Repository name: `Hades-codes`
- Visibility: **Public**
- Tick **Add a README file** if creating it from scratch
- Create the repository

If the repository already exists, do not create a duplicate. Open it and add/replace the files there.

## 2. Upload the files

Unzip this package. In the `hades_profile_starter` folder you will find:

- `README.md`
- `assets/hades-banner.gif`
- `assets/boot-sequence.gif`
- `assets/interruptai-wave.gif`
- `assets/hades-radar.gif`
- `assets/hades-mark.svg`

In the `Hades-codes` repository, use **Add file → Upload files**. Upload `README.md` and the entire `assets` folder, preserving the folder structure. Commit the changes to the default branch (usually `main`).

## 3. Check the profile

Open https://github.com/Hades-codes and refresh. The profile README should appear near the top.

## 4. Personalize before publishing

Review the wording in `README.md` and change anything that does not describe you accurately. In particular:

- Keep the technologies you genuinely use; remove any badge that overstates your experience.
- Add your preferred contact/social link only if you want it public.
- Keep the InterruptAI details aligned with the current repository README.
- Replace the demo link or add one only if it is live and working.

## 5. Animation notes

GitHub supports GIF images in README content. GitHub's documentation says SVG files do not support inline scripting or animation, so this package uses GIFs for motion and a static SVG for the emblem. The animations loop; they do not require JavaScript, CSS, a hosting service, or a GitHub Action.

## Optional: upload using Git locally

```bash
git clone https://github.com/Hades-codes/Hades-codes.git
cd Hades-codes
# Copy README.md and the assets/ folder from this package into this directory.
git add README.md assets/
git commit -m "Build HADES futuristic profile README"
git push
```

If the profile repository has not been created yet, create it on GitHub first, then clone it.
