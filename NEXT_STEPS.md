# What the team needs to do

Everything that can be done with code is done. What's left needs people: the Indian dataset, the final numbers, and the write-up. Follow these steps in order.

## 1. Collect and label the Indian accounts (most important)

This is the research contribution, so nothing else can be finished without it. Target: **400 accounts, about 135 each**. There's no typing: you take screenshots and sort them into folders.

1. Read `data/indian/LABELLING_GUIDE.md` together (5 minutes).
2. Each member screenshots about **135 public Indian profiles**, showing the top section with posts, followers, following and bio. Aim for roughly half likely-fake and half real.
3. Each member sorts their own screenshots into `fake`, `real` and `unsure` folders. That's the first label.
4. Hand the screenshots, unsorted, to the next member, who sorts them separately. That's the second label.
5. Zip both sortings and send them to Claude, who fills `data/indian/FakeFinder_Indian_Dataset.xlsx` from the screenshots. Then delete the screenshots.

Budget about an hour each. Send the first 20 early so the format can be checked.

## 2. Put the data on GitHub

1. In Google Sheets choose **File > Download > Comma-separated values (.csv)**.
2. Rename the file to exactly `indian_accounts.csv`.
3. On https://github.com/nishthaneelabh/fakefinder open the `data/indian` folder, then choose **Add file > Upload files**, drop the CSV in and click **Commit changes**.

## 3. Run the experiments

1. Open `notebooks/FakeFinder_Review2.ipynb` in Google Colab: go to colab.research.google.com, choose **File > Open notebook > GitHub**, and paste the repo link.
2. Choose **Runtime > Run all**.
3. Add a cell at the end and run `!python scripts/review3_extras.py`.
4. New results appear in `results/`:
   - `results.json`: labeller agreement (Cohen's kappa) and the A/B/C generalization experiment
   - `generalization.csv`: Table III for the paper
   - `indian_feature_test.csv`: whether the India-specific features help
5. Download these files (Colab's folder icon on the left), or share the numbers with Claude and ask for the Review 3 deck and the paper to be completed.

## 4. Show the web app (Review 3 demo)

On a laptop with Python installed:

```bash
git clone https://github.com/nishthaneelabh/fakefinder.git
cd fakefinder
pip install -r requirements.txt
python scripts/run_experiments.py
python scripts/review3_extras.py
streamlit run app/streamlit_app.py
```

A browser tab opens with the app. Practise with a fake-looking profile (0 posts, 14 followers, 2,380 following, no picture) and a normal one.

## 5. Finish the paper (2 marks)

1. Open `reports/FakeFinder_Paper_Draft.docx`. Every yellow `[FILL ...]` needs your numbers or names.
2. Ask your faculty which conference or journal to target. Then copy the text into that venue's template (most IEEE conferences in India use the IEEE two-column template).
3. Reference 10 is now complete (Kaushik et al., 2022).
4. All three members read it once, then submit.

## 6. Review 3 presentation

Once step 3 has produced results, ask Claude to build the Review 3 deck in the same style as Reviews 1 and 2. Give it the files from `results/`.

## Checklist

- [ ] Names and register numbers on all decks and the paper
- [ ] 400 Indian accounts, two labels each
- [ ] `indian_accounts.csv` uploaded to GitHub
- [ ] Notebook run; Table III numbers in hand
- [ ] App demo practised
- [ ] Paper placeholders filled; venue chosen
- [ ] Review 3 deck built and rehearsed
