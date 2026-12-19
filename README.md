![CareerForge](docs/showcase/banner.jpg)

# CareerForge

[Try the app](https://careerforgeofficial.streamlit.app/) · [Meet the team](https://vishant-kataria.github.io/careerforge/HTML/team.html) · [Application](app.py)

CareerForge helps students plan what to learn next. The Streamlit app uses Gemini to review a résumé and suggest a learning path. Team The Renegades built the prototype during the 24-hour Hack AI 2.0 event.

![CareerForge landing page](docs/showcase/screen.jpg)

### How the app handles a request

```mermaid
flowchart LR
  Student --> App[Streamlit interface]
  App -->|Career guidance| Gemini
  Gemini --> App
  App --> Data[Database adapter]
  Data --> Local[(SQLite)]
  Data --> Hosted[(PostgreSQL)]
```

### Try it

Use a fictional student profile or a sample résumé with personal details removed. Explore the feedback and compare the suggested skills with the role you have in mind. AI features can send the content you provide to Gemini.

### Local setup

From the repository root, activate a Python virtual environment and install the dependencies.

```sh
python -m pip install -r requirements.txt
```

Set `GEMINI_API_KEY` in your private Streamlit secrets for AI features. The database layer supports local SQLite and an optional PostgreSQL connection through `DATABASE_URL`. Keep credentials outside version control.

```sh
python -m streamlit run app.py
```

Open the local URL Streamlit prints. If AI feedback is unavailable, check the Gemini configuration before changing the database.

### Project map

| File | Responsibility |
| --- | --- |
| [app.py](app.py) | Student interface, career guidance and Gemini requests |
| [database.py](database.py) | Database connections and persistence |
| [static/landing.html](static/landing.html) | Landing page |
| [.streamlit/config.toml](.streamlit/config.toml) | Streamlit configuration |

### Team The Renegades

**Vishant Kataria** (team lead) · **Kulrajveer Singh** · **Shubh Singh Bhadauriya** · **Rishu**

Thanks to the Hack AI 2.0 organizers and mentors.
