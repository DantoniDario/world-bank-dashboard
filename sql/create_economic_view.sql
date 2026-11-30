
CREATE OR REPLACE VIEW vw_economic_indicators AS
SELECT
    country_code,
    country,
    year,
    MAX(value) FILTER (
        WHERE indicator_code = 'NY.GDP.MKTP.CD'
    ) AS gdp,
    MAX(value) FILTER (
        WHERE indicator_code = 'NY.GDP.PCAP.CD'
    ) AS gdp_per_capita,
    MAX(value) FILTER (
        WHERE indicator_code = 'NY.GDP.MKTP.KD.ZG'
    ) AS gdp_growth,
    MAX(value) FILTER (
        WHERE indicator_code = 'FP.CPI.TOTL.ZG'
    ) AS inflation,
    MAX(value) FILTER (
        WHERE indicator_code = 'SL.UEM.TOTL.ZS'
    ) AS unemployment,
    MAX(value) FILTER (
        WHERE indicator_code = 'SP.POP.TOTL'
    ) AS population
FROM world_bank_indicators
GROUP BY country_code, country, year;
