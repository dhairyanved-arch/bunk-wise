# Deploying to Cloudflare Pages

The `site/` folder is the finished website. It needs no build step. Pick **one** of the two options below.
They are exclusive: Cloudflare does not let a project made by drag and drop switch to GitHub later.

## Option A: connect this GitHub repository (recommended)

Every push to the main branch then publishes automatically, with nothing to upload by hand.

1. Sign in at <https://dash.cloudflare.com>.
2. Open **Workers & Pages**, choose **Create application**, then **Pages**, then **Connect to Git**.
3. Allow Cloudflare to read this repository and select it.
4. Project name: `bunk-wise`. Production branch: `main`.
5. Build command: leave empty. Build output directory: `site`.
6. **Save and Deploy**. The site will be at `https://bunk-wise.pages.dev`.

## Option B: drag and drop (no GitHub needed)

1. In **Workers & Pages**, choose **Create application**, **Get started**, then **Drag and drop your files**.
2. Name the project `bunk-wise`, drag the whole `site/` folder in, then **Deploy site**.
3. To update later: open the project, choose **Create a new deployment**, and drag the new `site/` folder in.

## After the first deploy

- Open the address on a phone and a computer and go through the welcome and setup.
- To release an update: run `python3 tools/build.py` and `python3 tools/make_site.py`, change the `CACHE` name in `tools/make_site.py` (so phones pick up the new version), then push (Option A) or upload (Option B).
- Keep the address the same forever. People's data is stored under it.

Docs: <https://developers.cloudflare.com/pages/get-started/direct-upload/>
