# Marvel Universe Pro (Python Repository)

A mature, dark-themed **Marvel Archive & Analytics Dashboard** built strictly in **Python** using **Streamlit**, **Pandas**, and **Plotly**.

## Included Datasets
- **MCU Films (`MOVIES`)**: Phases 1–7, including *The Fantastic Four: First Steps* (2025), *Spider-Man: Brand New Day* (2026), *Avengers: Doomsday* (2026), *Avengers: Secret Wars* (2027), and Phase 7 announced slate.
- **Series & Animation (`SERIES`)**: Phase 6 Disney+ / Marvel Television & Animation lineup.
- **Marvel Comics (`COMICS`)**: 2025–2026 major events (*One World Under Doom*, *Avengers: Armageddon*, *DNX*, *Age of Revelation*, *Imperial*) plus iconic Bronze Age to Modern classics.
- **Characters (`CHARACTERS`)**: Power grid profiles for interactive radar comparisons.

## Run in VS Code
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to GitHub & Streamlit Community Cloud
1. Initialize Git: `git init && git add . && git commit -m "Initial Marvel Universe Pro release"`
2. Push to a GitHub repository.
3. Visit [share.streamlit.io](https://share.streamlit.io/), select your repo, and set `app.py` as the entrypoint.
