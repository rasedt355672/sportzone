# SportZone automatic football data

## 1. Add the files
Upload/merge the contents of this folder into the root of your GitHub repository:
- `index.html`
- `data/matches.json`
- `scripts/update_matches.py`
- `.github/workflows/update-sports.yml`

## 2. Get an API token
Create a free account at https://www.football-data.org/client/register and copy your API token.
Free plan coverage and request limits are controlled by the provider and can change.

## 3. Save the token as a GitHub Actions secret
In your repository open:
Settings -> Secrets and variables -> Actions -> New repository secret

Name: `FOOTBALL_DATA_TOKEN`
Secret: paste your football-data.org API token

Never put the token in index.html or any public file.

## 4. Enable Actions and run once
Open the Actions tab, enable workflows if GitHub asks, select "Update football matches", then click "Run workflow".
The schedule is every 30 minutes. GitHub scheduled workflows may be delayed and are not guaranteed to run at an exact minute.

## Notes
- This starter integration fetches football matches only.
- The provider's free tier may restrict available competitions and request frequency.
- GitHub Pages must publish from the branch/root where index.html and data/matches.json are committed.
- Browser displays the published JSON; GitHub Actions updates the JSON. This keeps the API token off the public website.
