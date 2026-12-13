
# Queen's NightLink 🍺
### Kingston's Late-Night Shuttle

**Good nights out. Safer rides home.**

## Live Application

Try Queen's NightLink here: [https://your-render-url.onrender.com](https://queens-nightlink.onrender.com)

## Project Overview

Queen's NightLink is a proposed late-night shuttle prioritization tool designed to help students transport safely on a night out. Students are going out no matter what. Where high costs of ride apps often deter students from taking the safe option, this shuttle aims to provide an free alternative.

The application ranks Kingston nightlife locations according to their estimated crowd sizes, helping identify which locations should receive priority when allocating shuttle services. It is not a measure of actual ride requests.

## How It Works

The application uses a manually implemented Quick Sort algorithm to rank locations in descending order based on estimated crowd size.

Users can:
- View and edit the list of shuttle locations.
- Add new locations and estimated crowd sizes.
- Sort locations by estimated crowd size.
- Follow the Quick Sort algorithm step by step.
- View the final ranked list of locations.

## Algorithm

Quick Sort selects a pivot and partitions the locations into three groups:

- Higher: locations with larger estimated crowds.
- Equal: locations with the same estimated crowd as the pivot.
- Lower: locations with smaller estimated crowds.

The algorithm recursively sorts the higher and lower partitions before combining them into the final ranking.

## Technologies

- Python
- Gradio
- Quick Sort

## Running the Application

Install the required dependencies:

```bash
pip install -r requirements.txt


This README gives you a good starting point and explains the limitations of your algorithm rather than overstating what it does.

**Next:** Run `!ls` again. You should now have all three files: `app.py`, `requirements.txt`, and `README.md`.

Once you've confirmed that, we'll move on to GitHub, where we'll store your project before connecting it to Render.
