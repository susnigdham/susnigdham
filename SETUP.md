# Setup

1. Create public repository `susnigdham/susnigdham` with a README if it does not already exist.
2. Clone it: `git clone https://github.com/susnigdham/susnigdham.git`.
3. Copy the contents of this package into that clone, including the hidden `.github` directory. Do not copy the outer folder itself. Replace README.md if desired; back up an existing README first.
4. In the clone run `git add .`, `git commit -m "Launch SUSHI.exe profile"`, and `git push origin main` (substitute the default branch if different).
5. In repository Settings > Actions > General ensure Actions and Platane/snk are allowed. The workflow requests contents: write; if policy blocks writes, allow it where permitted.
6. Open Actions > Refresh profile artwork > Run workflow on the default branch. Check the run log. It replaces the three placeholder SVGs with actual data. No personal access token is required for public data.
7. Visit https://github.com/susnigdham. The workflow is scheduled daily at 03:17 UTC (08:47 IST); scheduled runs may be delayed or disabled after inactivity. Manually rerun as needed.

The statistics reflect data visible to the automatic repository token. A sparse skyline is normal for a new or lightly active account. Profile images may be cached. The custom artwork uses SVG animation; static rendering is still readable if an image viewer disables animation. GitHub theme changes do not change the deliberately dark purple artwork.

Credits: contribution snake generated using https://github.com/Platane/snk (see upstream license). All other SVG artwork and Python renderer are included locally.
