<p align="center">
  <img src="https://raw.githubusercontent.com/BieNew22/Solved-Box/refs/heads/main/img/img0.png" alt="Example solved-box profile" width="500">
</p>

<h3 align="center">✨ solved-box</h3>

<p align="center">
  <img src="https://img.shields.io/badge/language-python-blue?style" alt="Python">
  <img src="https://img.shields.io/github/license/BieNew22/Solved-Box" alt="License">
  <img src="https://img.shields.io/github/stars/BieNew22/Solved-Box" alt="Stars">
  <img src="https://img.shields.io/github/forks/BieNew22/Solved-Box" alt="Forks">
</p>

Display your solved.ac profile in a GitHub Gist. GitHub Actions updates the Gist automatically each day.

Inspired by [productive-box](https://github.com/maxam2017/productive-box/).

## Setup

### 1. Create a public Gist

1. Go to [GitHub Gist](https://gist.github.com/) and create a **public** Gist with a placeholder file and content.
2. Copy the Gist ID from its URL. For example, in
   `https://gist.github.com/BieNew22/e8cafc40adadb1b28963cf3bf77e9968`,
   the Gist ID is `e8cafc40adadb1b28963cf3bf77e9968`.

The workflow will replace the file's name and content with your solved.ac profile.

### 2. Create a GitHub token

1. Go to [GitHub's classic personal access token page](https://github.com/settings/tokens/new).
2. Create a token using the GitHub account that owns the Gist. Select only the **gist** scope:

   <img src="https://raw.githubusercontent.com/BieNew22/Solved-Box/refs/heads/main/img/img1.png" alt="GitHub token scopes with gist selected" width="500">

3. Copy the token and keep it private. You will add it as a repository secret.

### 3. Create a solved.ac app

1. Go to [solved.ac Backstage](https://backstage.solved.ac/en/developer/apps).
2. Create a new app and obtain its client ID and client secret.
3. Keep the client secret private. You will add both values as repository secrets.

### 4. Set up your fork

1. Fork this repository.
2. Open the **Actions** tab in your fork and enable workflows if prompted.
3. In your fork, go to **Settings > Secrets and variables > Actions**.
4. Under **Secrets**, select **New repository secret** and add each of the following:

   | Name | Value |
   | --- | --- |
   | `GH_TOKEN` | Your GitHub personal access token with the `gist` scope. |
   | `GIST_ID` | The ID of your public Gist. |
   | `USER_NAME` | Your solved.ac username, for example `newbie22`. |
   | `CLIENT_ID` | Your solved.ac app's client ID. |
   | `CLIENT_SECRET` | Your solved.ac app's client secret. |

### 5. Run the workflow and pin your Gist

1. In your fork's **Actions** tab, select **Update gist**.
2. Select **Run workflow** to update your Gist for the first time.
3. Check that the workflow succeeds and your Gist contains your solved.ac profile.
4. Pin the Gist to your GitHub profile.

The workflow also runs daily at **21:00 UTC** and when changes are pushed to the fork's `main` branch.
