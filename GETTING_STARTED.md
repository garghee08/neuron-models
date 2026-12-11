# Getting started (about 30 minutes, tonight)

## 1. Get Python running (pick one)
**Easiest: Google Colab (nothing to install).**
1. Make the GitHub repo first (step 2), then open https://colab.research.google.com.
2. In a new notebook cell run:
   `!git clone https://github.com/<your-username>/neuron-models.git` and then `%cd neuron-models/notebooks`
3. File > Open notebook > GitHub tab > paste your repo URL to open each notebook.
4. To save work back to GitHub, use File > Save a copy in GitHub.

**Better long term: your own laptop.** Install Python 3.11+ (python.org or Anaconda) and VS Code with the Python and Jupyter extensions. Then in a terminal in this folder:
`pip install -r requirements.txt`, then open the notebooks in VS Code.

## 2. Put it on GitHub (do this on day one)
1. Make a free account at github.com, using a professional username (e.g. gargibannur).
2. New repository > name it `neuron-models` > Public > Create.
3. Upload this whole folder (drag and drop on the repo page works), or use GitHub Desktop.
4. Commit little and often: "LIF simulation passes checks", "HH gates plotted". A steady commit history is itself evidence of how you work.

## 3. How to work through the notebooks
- Work in order: 01, then 02, then 03. Each `# TODO` is yours to write; run the `check_...` cell after each one.
- A red cross gives a hint, not the answer. Stuck for more than 30 minutes? Ask (a lab TA, NeuroSoc, Neuromatch's Discord, or Claude). Explain what you tried first.
- Answer the "think like a researcher" questions in the markdown cells. These short paragraphs turn code into a research project.
- Figures save to `figures/`, and the README already points to them.

## 4. Suggested schedule (Project 1)
| Session | Goal | Done when |
|---|---|---|
| 1 (tonight) | Set up Colab or laptop + GitHub; read the LIF intro | Repo is public on GitHub |
| 2 | Notebook 01 steps 1-2 | `check_lif` all green |
| 3 | Derive the LIF rate on paper; notebook 01 steps 3-5 | `lif_fI.png` saved |
| 4 | Notebook 02 steps 1-2 | `check_gating` and `check_hh` green |
| 5 | Notebook 02 steps 3-5 | three HH figures saved |
| 6 | Notebook 03 extension (pick one) | one extension figure |
| 7 | Write README; ask a friend to read it in 60 seconds | README complete, CV updated with the link |
