# Blinkit GenAI – Retail Sales Intelligence

An end-to-end retail analytics application that combines traditional data analysis with Generative AI to automate business reporting and support management decision-making.

## Business Problem

Retail managers need to interpret sales performance, identify high-performing product categories and develop actionable business strategies. Manual analysis and report preparation can be repetitive and time-consuming.

This project demonstrates how Generative AI can transform calculated business metrics into structured management reports through an interactive analytics application.

## Project Objectives

- Analyse overall retail sales performance.
- Identify top-performing product categories by revenue and sales volume.
- Compare revenue contribution against units sold.
- Automate management reporting using a Large Language Model (LLM).
- Reduce unsupported AI-generated claims through data-grounded prompt engineering.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Application logic |
| Pandas | Data validation, transformation and analysis |
| Google Gemini API | Generative AI integration |
| JSON | Structured business metrics |
| Streamlit | Interactive analytics application |
| HTML & CSS | Basic interface customization |
| Jupyter Notebook | Exploratory data analysis |
| GitHub | Project documentation and version control |

## Dataset

This project uses two retail datasets obtained from a publicly accessible GitHub repository:

- `blinkit_products.csv` — Product master data.
- `blinkit_order_items.csv` — Transaction-level order items.

The datasets are connected using `product_id`.

This is an independent educational case study and is not affiliated with Blinkit. The authenticity of the dataset as official company data has not been verified.

## Project Architecture

```mermaid
flowchart TD
    A[CSV Datasets] --> B[Data Validation]
    B --> C[Data Merging]
    C --> D[KPI Calculations using Pandas]
    D --> E[Streamlit Dashboard]
    D --> F[Dictionary and JSON]
    F --> G[Prompt Engineering]
    G --> H[Gemini API]
    H --> I[AI Management Report]
    I --> J[Report Download]
```

## Key Business Metrics

| KPI | Result |
|---|---:|
| Total Revenue | ₹49,72,415.43 |
| Total Orders | 5,000 |
| Average Order Value | ₹994.48 |
| Highest Volume Category | Dairy & Breakfast |
| Units Sold in Leading Category | 1,114 |

## Key Business Findings

- Dairy & Breakfast recorded the highest sales volume.
- Household Care ranked second in units sold, with 1,078 units.
- Pet Care recorded 1,003 units sold.
- Revenue and sales volume rankings should be evaluated together when assessing category performance.
- Historical growth, actual profitability and long-term demand cannot be established from the supplied reporting metrics.

## Generative AI Implementation

The application uses Pandas to calculate numerical KPIs before passing structured JSON metrics to Gemini.

The LLM generates:

- Executive summaries.
- Overall sales performance analysis.
- Category-level insights.
- Revenue and volume comparisons.
- Business recommendations.
- Relevant analytical limitations.

This approach separates deterministic numerical calculations from AI-generated interpretation.

## AI Reliability and Error Handling

- Data-grounded prompt engineering.
- Explicit constraints against invented figures and dates.
- Manual evaluation of initial AI-generated outputs.
- Password-masked API key input.
- Empty API key validation.
- Exception handling for API failures.
- User-friendly messages for service availability and usage-limit errors.

## Application Features

- Interactive Streamlit interface.
- Business KPI cards.
- Category revenue and sales volume charts.
- AI-generated management reports.
- Downloadable Markdown reports.
- Blinkit-inspired dashboard theme.
- Session State implementation to retain generated reports across reruns.
## Application Preview

### Sales Intelligence Dashboard
![Dashboard](Screenshots/dashboard.png)

### AI-Generated Management Report
![AI Report](Screenshots/ai_report.png)

### Business Recommendations and Report Export
![Download Report](Screenshots/report_download.png)

## Installation and Usage

1. Download or clone the repository.
2. Open a terminal inside the project folder.
3. Install the required dependencies.

```bash
python -m pip install -r requirements.txt
```

4. Ensure the required CSV files are available in the project directory.
5. Launch the application.

```bash
python -m streamlit run app.py
```

6. Enter your own Gemini API key.
7. Click **Generate AI Report**.

## Limitations

- The dataset does not establish historical sales trends.
- The generated report requires human validation.
- LLM responses may contain unsupported interpretations.
- API availability and usage limits depend on the external AI provider.
- Final Session State verification and revised AI output validation are pending.

## Future Enhancements

- Automated AI output validation.
- Automatic retries and fallback models.
- Dynamic dataset uploads.
- SQL database integration.
- Category-level profitability analysis.
- Interactive natural-language business questions.
- The analysis uses a third-party Blinkit case study dataset.


The original source and redistribution licence could not
be verified. Raw datasets are therefore not included.

To run the application locally, obtain the following
compatible CSV files and place them in the project folder:

- blinkit_products.csv
- blinkit_order_items.csv

This is an independent educational project and is not
affiliated with Blinkit.

## Author

Depana Joshi

Data Analytics | Business Intelligence | Applied Generative AI
