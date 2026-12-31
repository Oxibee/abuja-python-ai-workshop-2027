# Abuja Python & Applied AI Workshop 2027

**A 3-Day Intensive, Free Hands-On Workshop from Python Foundations to Practical AI**

- **Dates:** Thursday–Saturday, **10–12 June 2027** (09:00 – 16:30 WAT daily | **6.5 instruction hours/day**, **19.5 hours total**)
- **Location:** **Abuja, FCT, Nigeria** *(Exact venue TBA — confirmed venue details will be shared with registered participants in March 2027)*
- **Lead Organizer:** **Blessing Iwuchukwu**
- **Target Participants:** 45–50 undergraduate & postgraduate students, NYSC members, and early-career STEM learners across Abuja
- **Mentorship Ratio:** **5 dedicated mentors** (1 mentor per 9–10 participants, structured in 5 learning pods)
- **Public Event Website:** https://oxibee.github.io/abuja-python-ai-workshop-2027/
- **Sponsorship Prospectus:** https://oxibee.github.io/abuja-python-ai-workshop-2027/sponsors.html ([Markdown copy](SPONSORSHIP_PROSPECTUS.md))
- **Contact & Code of Conduct Reporting:** `iblessingozioma@gmail.com`

---

## Curriculum Overview & Learning Outcomes

| Day | Date | Focus | Instruction Hours | Core Materials |
| :--- | :--- | :--- | :---: | :--- |
| **Day 1** | Thu, 10 June 2027 | **Python Foundations & Problem Solving** | 6.5 hrs | [Notebook 1A](day1-python-foundations/day1_01_python_setup_and_basics.ipynb) · [Notebook 1B](day1-python-foundations/day1_02_control_flow_loops_and_debugging.ipynb) · [Notebook 1C](day1-python-foundations/day1_03_functions_and_cli_tracker.ipynb) · [Worksheet](day1-python-foundations/worksheet_day1.md) · [Slides](slides/day1_python_foundations.md) |
| **Day 2** | Fri, 11 June 2027 | **Intermediate Python & Real-World Data Workflows** | 6.5 hrs | [Notebook 2A](day2-python-data/day2_01_data_structures_and_error_handling.ipynb) · [Notebook 2B](day2-python-data/day2_02_file_io_and_numpy.ipynb) · [Notebook 2C](day2-python-data/day2_03_pandas_cleaning_and_visualization.ipynb) · [Dataset](day2-python-data/data/abuja_agrifood_data.csv) · [Worksheet](day2-python-data/worksheet_day2.md) · [Slides](slides/day2_python_data_workflows.md) |
| **Day 3** | Sat, 12 June 2027 | **Applied Machine Learning & Practical AI with Python** | 6.5 hrs | [Notebook 3A](day3-python-applied-ai/day3_01_scikit_learn_ml_pipeline.ipynb) · [Notebook 3B](day3-python-applied-ai/day3_02_model_evaluation_and_applied_ai.ipynb) · [Notebook 3C](day3-python-applied-ai/day3_03_guided_capstone_and_showcase.ipynb) · [Capstone Templates](day3-python-applied-ai/capstone-templates/) · [Worksheet](day3-python-applied-ai/worksheet_day3.md) · [Slides](slides/day3_applied_ai_and_ml.md) |

### Daily Schedule (Days 1–3)
- **09:00 – 11:00 (2.0 hrs):** Session A — Core Concepts & Live Coding (`dayX_01`)
- **11:00 – 11:30 (30 mins):** Break 1 — Morning Refreshments & Networking
- **11:30 – 13:30 (2.0 hrs):** Session B — Deeper Concepts & Guided Exercises (`dayX_02`)
- **13:30 – 14:00 (30 mins):** Break 2 — Lunch
- **14:00 – 16:30 (2.5 hrs):** Session C — Applied Hands-On Lab / Capstone & Pod Review (`dayX_03`)

---

## Repository Structure

```text
abuja-python-ai-workshop-2027/
├── README.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── requirements.txt
├── python_quick_reference_cheatsheet.md
├── day1-python-foundations/
│   ├── day1_01_python_setup_and_basics.ipynb
│   ├── day1_02_control_flow_loops_and_debugging.ipynb
│   ├── day1_03_functions_and_cli_tracker.ipynb
│   ├── worksheet_day1.md
│   └── solutions_day1.py
├── day2-python-data/
│   ├── day2_01_data_structures_and_error_handling.ipynb
│   ├── day2_02_file_io_and_numpy.ipynb
│   ├── day2_03_pandas_cleaning_and_visualization.ipynb
│   ├── data/abuja_agrifood_data.csv
│   ├── worksheet_day2.md
│   └── solutions_day2.py
├── day3-python-applied-ai/
│   ├── day3_01_scikit_learn_ml_pipeline.ipynb
│   ├── day3_02_model_evaluation_and_applied_ai.ipynb
│   ├── day3_03_guided_capstone_and_showcase.ipynb
│   ├── worksheet_day3.md
│   └── capstone-templates/
│       ├── template_1_spoilage_risk_predictor.py
│       ├── template_2_student_performance_analyzer.py
│       └── template_3_clean_energy_estimator.py
├── slides/
│   ├── day1_python_foundations.md
│   ├── day2_python_data_workflows.md
│   └── day3_applied_ai_and_ml.md
└── docs/
    ├── index.html
    ├── code-of-conduct.html
    ├── styles.css
    └── app.js
```

---

## Local Setup (Optional — Google Colab Also Supported)

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

Every notebook also includes a one-click **Open in Colab** badge so participants with low-spec laptops can run all labs directly in their browser.

---

## Code of Conduct

All attendees, mentors, and organizers must adhere to our [Code of Conduct](CODE_OF_CONDUCT.md). To report an issue or ask questions, email **`iblessingozioma@gmail.com`**.

## License

All workshop code, notebooks, datasets, and worksheets are openly licensed under the [MIT License](LICENSE).
