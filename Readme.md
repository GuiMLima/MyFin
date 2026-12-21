# MyFin

MyFin is a Python application that updates information about financial indicators, fetching and exposing data to Power BI.

## Financial Indicators
- **CDI (Certificado de Depósito Interbancário):** Used for loans between Brazilian banks. 
- **Selic (Sistema Especial de Liquidação e de Custódia):** The Brazilian economic interest rate, defined by Copom (Central Bank) every 45 days. Useful as a base for loans, financing and fixed income.
- **IPCA (Índice Nacional de Preços ao Consumidor Amplo):** Calculated monthly by IBGE and shows how the cost of living (food, transport, health, education) changes. 

| Series Code | Indicator      | Frequency & Unit           | Source      | 
| ----------- | -------------- | -------------------------- | ----------- |
| 432         | Selic Target   | Daily (% per year)         | Copom / BCB |
| 4389        | CDI Annualized | Business days (% per year) | B3          |
| 13522       | IPCA 12-Month  | Monthly (% over 12 months) | IBGE / BCB  |

## Technologies
- Vercel (Hosting)
- Python (FastAPI)
- PWA (Progressive Web App)
- Power BI