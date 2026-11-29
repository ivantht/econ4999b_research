---
title: "Can Institutions Buffer for Emerging Market Exchange Rates Movement under Geopolitical Shocks?"
author: "Chun Wai Tsui, Hiu Tong Tsoi, Wing Sum Chan"
date: "November 2026"
date-format: "MMMM YYYY"
abstract: |
  Does stronger institutional quality protect emerging market exchange rates under geopolitical shocks? This paper examines whether institutional quality cushions the association between geopolitical risk and the real effective exchange rate. Using annual-frequency data, we find that geopolitical risk has a significant effect on exchange rate movements in emerging markets. Expanding on this result, we test two potential mechanisms: (i) the debt-to-GDP ratio and capital flows, and (ii) capital flow volatility. We verify whether these variables serve as channels that capture the effect of institutional quality on exchange rates. Our analysis reveals that higher government effectiveness and lower geopolitical risk are each independently associated with higher capital flow volatility. However, we do not identify any significant interaction effects between institutional quality and geopolitical risk. We therefore cannot conclude that there is a cushioning mechanism of institutions operating through debt and capital flows. Taken together, this study enhances our understanding of the relationship between geopolitical risk, institutional quality, and exchange rates.
header-includes:
  - \usepackage{needspace}
  - \renewcommand{\arraystretch}{1.4}
format:
  html:
    css: final_paper.css
    number-sections: true
    toc: false
    format-links: false
  pdf:
    header-includes:
      - \usepackage{tikz}
    documentclass: article
    fontsize: 10pt
    papersize: letter
    geometry: margin=1.2in
    number-sections: true
    tbl-cap-location: top
    fig-cap-location: bottom
---

# Introduction

In emerging markets, both geopolitical risk and institutional quality are determinants of exchange rates. Geopolitical events, including war, terrorism, and tensions between states, can disrupt trade and alter investors' expectations. Geopolitical uncertainty may affect cross-border investment and hence exchange rates. At the country level, emerging economies experience different exchange rate fluctuations despite having comparable exposure to a geopolitical shock. On the other hand, stronger institutions are also associated with more stable exchange rates. For instance, more effective governments, credible rules, and accountable institutions may reassure investors and support policy responses during periods of uncertainty. A reasonable hypothesis is that both institutional quality and geopolitical risk may matter for exchange rates, but whether and how they interact in emerging markets remains uncertain. This gap motivates our investigation of whether institutions change the association between geopolitical risk and exchange rates. To test their interaction, we add institutional quality to a model that estimates the impact of geopolitical risk on exchange rates (Beirne & Renzhi, 2025). Previously, the authors have shown an association between higher geopolitical risk and greater capital-flow volatility.

To bridge our hypothesis to empirical modelling, our study adopts several variable measures. Institutional quality is measured by the Worldwide Governance Indicators (WGI). There are six quality measures: (i) Voice and Accountability; (ii) Political Stability; (iii) Government Effectiveness; (iv) Regulatory Quality; (v) Rule of Law; and (vi) Control of Corruption. A higher score indicates stronger institutions. Geopolitical risk is measured by the Geopolitical Risk Index (GPR). Developed by Dario Caldara and Matteo Iacoviello, GPR measures adverse geopolitical events and tensions by counting relevant articles in major newspapers. GPR is also standardized and country-specific. The real effective exchange rate (REER) is a country-specific, trade-weighted measure adjusted for relative prices across different economies. An increase in REER indicates real appreciation.

We find that after taking the mean of WGIs, REER shows a visible correlation with lagged quarterly and annual GPR. A reasonable explanation is that if GPR has an effect on REER, the effect is not instantaneous. Therefore, by reducing the frequency of changes in REER from monthly to quarterly and annual, the correlation between the cumulative change in REER and the GPR level increases. This finding prompts us to conduct modelling using three different data frequencies.

Next, we extend the geopolitical risk framework according to the baseline model from Beirne and Renzhi (2025) to encapsulate institutional quality effects. We add each of the six WGIs and its interaction with GPR to test whether the estimated GPR association differs with institutional quality. We control for domestic and global financial conditions, including policy rates, inflation, oil prices, market volatility, economic policy uncertainty, financial development, and public debt relative to GDP. We discover that only on an annual basis does GPR have a significant effect on REER movements. However, for all three frequencies, we do not observe any significant cushioning effect of WGIs. Therefore, we are motivated to test mechanisms to verify whether GPR has an indirect effect on REER movements through other confounding variables.

The two channels we propose to test are the "public-debt channel" and the "capital flow volatility channel." The "public-debt channel" uses either (i) capital flows or (ii) the debt-to-GDP ratio as a dependent variable. The model regresses capital flows or the debt-to-GDP ratio using the same model specifications as in our prior REER movement study. The "capital flow volatility channel" regresses capital flow volatility using the same set of controls. We verify whether these variables are channels that capture the effect of institutional quality on exchange rates. In (i) the capital flow model, the annual capital flow interactions between WGIs and GPR are insignificant. In (ii) the debt-to-GDP ratio model, five interactions are significantly negative. The GPR main coefficient is negative and significant only in the political-stability specification, a direction that suggests geopolitical risk increases public debt burdens. A counterargument to this result is that the debt-to-GDP ratio reflects public financing structures and government spending rather than the risk and return of individual private investors.

To bring the analysis to private-sector flows, we examine the "capital flow volatility channel." For all results using monthly, quarterly, and annual-frequency data, the interaction between WGI and GPR remains insignificant. We reveal that higher government effectiveness and lower geopolitical risk are each independently associated with higher capital flow volatility. However, we do not identify any significant interactions between institutional quality and geopolitical risk. We therefore cannot conclude that there is a cushioning mechanism of institutions through the "capital flow volatility" channel.

The remaining parts of the paper are organized as follows. In Section 2, we conduct a literature review on how we select the baseline model. In Section 3, we provide an overview of the data we have gathered. In Section 4, we present the results on the correlation between WGI, GPR, and REER, as well as the findings from the two channels. Section 5 summarizes our paper.

# Literature Review

## Related Literature

Renzhi and Beirne (2025) examine how global shocks affect monetary policy transmission in 24 emerging economies using panel local projections from 2000 to 2022. They find that adverse global conditions can weaken the responses of output and inflation to monetary policy, while financial development can partly offset this weakening. Their findings motivate our inclusion of global financial conditions and financial development as controls, and illustrate why country characteristics may matter when economies face external shocks. The study does not directly test geopolitical risk's interaction with institutional quality or its effect on exchange rates.

Caldara and Iacoviello (2022) develop a newspaper-based index of geopolitical risk that captures adverse events and associated threats. They find that higher risk foreshadows lower investment and employment and is associated with greater downside economic risks. Their work provides the basis for the country-specific geopolitical risk measure used in our analysis and supports treating geopolitical uncertainty as a relevant economic factor. We extend this motivation by examining whether the association between geopolitical risk and exchange rates varies across governance dimensions; their study does not itself establish that institutional interaction.

# Statistics

## Institutional Quality Data

Beirne and Renzhi (2025) find that higher geopolitical risk is associated with higher bond yields and lower stock prices. Their full-sample baseline exchange-rate effect is not statistically significant. The authors use country fixed-effects panel regressions on monthly data for 29 economies from 2000 to 2023, complemented by a panel structural VAR. Their baseline controls include domestic policy rates, industrial production and inflation; global oil prices, financial volatility and economic policy uncertainty; and financial development, central-bank independence and public debt relative to GDP.

For our analysis, we obtain data on institutional quality across 29 countries using indicators defined by the World Bank. Higher indicator values imply stronger institutions. The Worldwide Governance Indicators describe six aspects of institutional quality, summarized in Table 1 (World Bank, n.d.).

Table 1 describes the six dimensions of institutional quality used throughout the paper. The table helps distinguish institutional features that may affect investor confidence or policy responses in different ways. In the regressions, each dimension is represented by its corresponding Worldwide Governance. We include one indicator at a time alongside geopolitical risk and their interaction. Comparing the resulting estimates allows us to examine whether the association with risk differs across these institutional dimensions.

```{=latex}
\Needspace{3.5in}
\begingroup
\renewcommand{\arraystretch}{1.55}
\begin{longtable}{@{}p{0.35\linewidth}p{0.60\linewidth}@{}}
\caption{WGI aspects and descriptions}\label{tbl-wgi-aspects}
\toprule
WGI Aspect & Description \\
\midrule
\endfirsthead
\toprule
WGI Aspect & Description \\
\midrule
\endhead
\bottomrule
\endlastfoot
Voice and Accountability (VA) & Democratic participation and media freedom \\
\midrule
Political Stability (PS) & Absence of politically motivated violence \\
\midrule
Government Effectiveness (GE) & Public service and infrastructure quality \\
\midrule
Regulatory Quality (RQ) & Market-friendly policies and economic freedom \\
\midrule
Rule of Law (RL) & Property rights and contract enforcement \\
\midrule
Control of Corruption (CC) & Public transparency and anti-bribery enforcement \\
\end{longtable}
\endgroup
```

::: {.content-visible when-format="html"}
: WGI aspects and descriptions {#tbl-wgi-aspects}

| WGI Aspect | Description |
|:-----------|:------------|
| Voice and Accountability (VA) | Democratic participation and media freedom |
| Political Stability (PS) | Absence of politically motivated violence |
| Government Effectiveness (GE) | Public service and infrastructure quality |
| Regulatory Quality (RQ) | Market-friendly policies and economic freedom |
| Rule of Law (RL) | Property rights and contract enforcement |
| Control of Corruption (CC) | Public transparency and anti-bribery enforcement |
:::

## Variable Interpretation

Real Effective Exchange Rate (REER) is a trade-weighted measure of a currency's real value relative to its trading partners. In the analysis panel, the index is rebased to 2020 = 100; a higher value indicates real appreciation. The panel uses the BIS broad REER series for 28 countries and IMF IFS data for Ukraine. The monthly outcome is the change in log REER, so a positive value indicates an appreciation over the month.

Table 2 defines the principal variables and outcomes used in the analysis. It distinguishes the real exchange rate from public debt, capital flows and capital-flow volatility. It also identifies standardized geopolitical risk and the governance indicators used in the interaction terms. These definitions clarify both the units and the interpretation of changes before the results are compared. Depending on the specification, the models use REER changes, debt/GDP changes, flows or flow volatility as the outcome.

```{=latex}
\Needspace{4.3in}
```
: Description of variables {#tbl-variables}

| Variable          | Description                                                        |
|:------------------|:-------------------------------------------------------------------|
| Real effective exchange rate | Trade-weighted real exchange rate index; an increase indicates appreciation. The quarterly panel reports the mean index and the sum of monthly log changes. |
| Public debt/GDP | Country-specific general government gross debt as a percentage of GDP. |
| Capital flow | Quarterly cross-border flow in million US dollars; the annual model uses the mean of four quarterly flows. A separate capital-inflow measure records foreign investors' net purchases of domestic securities. The quarterly panel sums three monthly flows, in billion US dollars; negative values indicate net sales. |
| Capital-flow volatility | Three-month rolling standard deviation of monthly capital inflows, in billion US dollars. Quarterly and annual volatility measures average the monthly values. |
| $GPR_{i,t}^{z}$   | Country-standardized geopolitical risk.                            |
| $WGI_{i,t-1}$     | Lagged governance indicator.                                       |
| $y_{i,t}^{j}$     | Outcome: change in log REER, change in debt/GDP, capital flow, or capital-flow volatility, depending on the specification. |

Table 3 describes the domestic and global controls included to account for other conditions associated with the outcomes. Country-specific policy rates, inflation and financial development represent monetary, price and financial-system conditions. Global uncertainty measures and oil prices capture broader financial, policy and energy-market conditions shared across countries. Public debt/GDP is also a country-specific baseline control, but is defined in Table 2 because it is an outcome in the debt model. These controls are included with geopolitical risk, governance and their interaction in the relevant specifications. Their transformations and timing differ by model; including controls does not by itself establish causality.

```{=latex}
\Needspace{4in}
```
: Description of controls {#tbl-controls}

| Category | Control | Measurement | Role |
|:--|:--|:--|:--|
| Country-specific | Policy rate | Central-bank policy interest rate | Accounts for monetary tightening and easing. |
| Country-specific | Inflation | Year-on-year consumer-price inflation | Accounts for domestic price pressures. |
| Country-specific | Financial development | IMF Financial Development Index | Accounts for financial-system development. |
| Global | Economic policy uncertainty | Global economic policy uncertainty index | Accounts for global policy uncertainty. |
| Global | Financial uncertainty | CBOE VIX | Accounts for global financial-market uncertainty. |
| Global | Oil price | WTI crude oil price | Accounts for global energy-price shocks. |

Notes: Public debt/GDP is also a country-specific control in the baseline models and is described in the variable table above; it is the outcome in the debt model. Controls are transformed and timed according to each specification: generally changes are used, except log VIX, which enters in levels.

# Findings

## Methodology

The REER specifications relate changes in the real exchange rate to standardized geopolitical risk, institutional quality, their interaction, controls, and country fixed effects:

$$
\begin{aligned}
\Delta\log REER_{i,\tau}
  ={}& \beta_1 GPR_{i,t}^{z} + \beta_2 WGI_{i,s} \\
     &+ \beta_3(WGI_{i,s} \times GPR_{i,t}^{z})
     + \gamma'X_{i,s} + \delta_i + \varepsilon_{i,t}.
\end{aligned}
$$ {#eq-subsample}

Here, $GPR_{i,t}^{z}$ is standardized within country using monthly observations from 2000--2023, WGI is a governance score, $X$ denotes the controls, and $\delta_i$ denotes country fixed effects. Monthly REER uses $\tau=t$ and $s=t-1$; the next-quarter specification uses $\tau=t+1$ and $s=t-1$; the annual specification uses $\tau=s=t$, with the annual outcome and most controls expressed as changes from the previous year. The interaction coefficient describes how the GPR association changes with a one-point increase in WGI; the GPR coefficient is the association at a WGI score of zero. Standard errors are clustered by country.

The analysis also considers capital-flow levels and capital-flow volatility as potential channels. The first channel begins with a separate debt/GDP test of public-sector financial exposure before examining capital flows. Figure 1 summarizes the proposed relationships; the reported regressions do not by themselves establish that either channel transmits an effect to the exchange rate.

```{=latex}
\begin{figure}[htbp]
  \centering
  \begin{tikzpicture}[
    channel/.style={draw, align=center, text width=4cm, minimum height=1.4cm}
  ]
    \node[channel] (risk) at (0,0) {Geopolitical risk\\and institutional quality};
    \node[channel] (flows) at (5,1.2) {Debt-to-GDP ratio\\and capital flows};
    \node[channel] (volatility) at (5,-1.2) {Capital-flow volatility};
    \node[channel] (reer) at (10,0) {Real effective\\exchange rate};
    \draw[->] (risk.east) -- (flows.west);
    \draw[->] (risk.east) -- (volatility.west);
    \draw[->] (flows.east) -- (reer.west);
    \draw[->] (volatility.east) -- (reer.west);
  \end{tikzpicture}
  \caption{Proposed relationships and transmission channels}
  \label{fig:channels}
\end{figure}
```

```{=html}
<figure class="channels-figure">
  <svg viewBox="0 0 780 190" role="img" aria-label="Geopolitical risk and institutional quality connect to debt-to-GDP ratio and capital flows, and to capital-flow volatility; both connect to the real effective exchange rate.">
    <defs>
      <marker id="channel-arrowhead" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" />
      </marker>
    </defs>
    <g fill="white" stroke="black">
      <rect x="10" y="65" width="180" height="60" />
      <rect x="300" y="10" width="180" height="60" />
      <rect x="300" y="120" width="180" height="60" />
      <rect x="590" y="65" width="180" height="60" />
    </g>
    <g fill="none" stroke="black" marker-end="url(#channel-arrowhead)">
      <line x1="190" y1="95" x2="300" y2="40" />
      <line x1="190" y1="95" x2="300" y2="150" />
      <line x1="480" y1="40" x2="590" y2="95" />
      <line x1="480" y1="150" x2="590" y2="95" />
    </g>
    <g fill="black" text-anchor="middle" font-size="16">
      <text x="100" y="90">Geopolitical risk<tspan x="100" dy="20">and institutional quality</tspan></text>
      <text x="390" y="35">Debt-to-GDP ratio<tspan x="390" dy="20">and capital flows</tspan></text>
      <text x="390" y="155">Capital-flow volatility</text>
      <text x="680" y="90">Real effective<tspan x="680" dy="20">exchange rate</tspan></text>
    </g>
  </svg>
  <figcaption>Figure 1: Proposed relationships and transmission channels</figcaption>
</figure>
```

## Correlations and Institutional Quality

The relationship between governance and the GPR--REER correlation differs across quarterly and annual comparisons. The [correlation results](../1.%20Source%20of%20Truth/Correlation_GPR_REER.md) first calculate each country's Pearson correlation between GPR and REER changes, then correlate those country-level correlations with average WGI across 15 emerging economies. This descriptive comparison includes Ukraine, unlike the 14-country regressions. Annual REER changes here are sums of monthly log changes, not the change in annual mean log REER used in the annual regression.

Lagged quarterly and contemporaneous annual comparisons show more positive relationships with average WGI than the same-quarter comparison. Table 4 summarizes how country-level GPR--REER correlations relate to average governance across the six WGI dimensions. It reports separate descriptive comparisons for contemporaneous quarterly data, quarterly data with lagged GPR, and annual data. The purpose is to show whether countries with stronger institutions tend to have different historical risk--exchange-rate correlations. These numbers complement the regression analysis but are not coefficients from its interaction term or controls in the model. Differences in timing, aggregation and samples limit direct comparison with the regressions.

```{=latex}
\Needspace{3in}
```
: Cross-country correlations with average WGI {#tbl-reer-correlation}

| WGI dimension | Quarterly (lag 0) | Quarterly (lag 1) | Annual |
|:--|--:|--:|--:|
| Voice and accountability | 0.109 | 0.434 | 0.484 |
| Political stability | 0.061 | 0.252 | 0.407 |
| Government effectiveness | $-0.006$ | 0.082 | 0.260 |
| Regulatory quality | 0.006 | 0.220 | 0.360 |
| Rule of law | 0.051 | 0.216 | 0.381 |
| Control of corruption | 0.027 | 0.168 | 0.331 |

Notes: Quarterly lag 0 pairs GPR$_t$ with REER$_t$; quarterly lag 1 pairs GPR$_{t-1}$ with REER$_t$. The annual measure pairs GPR and REER changes in the same year.

A delayed exchange-rate response is a possible motivation for examining lagged quarterly data, but the correlations do not establish that delay. The annual comparison is contemporaneous, not lagged as described in the introduction. These are correlations with average WGI, not direct GPR--REER correlations. A separate pooled next-quarter fixed-effects regression with country-average WGI and no additional controls finds six positive but insignificant interactions at 10%. Average WGI includes later years. Neither analysis establishes a causal institutional effect.

```{=latex}
\clearpage
\captionsetup[subfigure]{labelformat=empty,textformat=empty,skip=0pt}
```

::: {#fig-reer-wgi layout-ncol=1}
![Voice and accountability](paper_figures/reer_va.png){#fig-reer-va width=72%}

![Political stability](paper_figures/reer_pv.png){#fig-reer-pv width=72%}

![Government effectiveness](paper_figures/reer_ge.png){#fig-reer-ge width=72%}

Annual GPR--REER correlation and average WGI across 15 emerging economies (1 of 2). Name positions are approximate where labels are shifted to avoid overlap.
:::

```{=latex}
\clearpage
\addtocounter{figure}{-1}
```

::: {#fig-reer-wgi-continued layout-ncol=1}
![Regulatory quality](paper_figures/reer_rq.png){#fig-reer-rq width=72%}

![Rule of law](paper_figures/reer_rl.png){#fig-reer-rl width=72%}

![Control of corruption](paper_figures/reer_cc.png){#fig-reer-cc width=72%}

Annual GPR--REER correlation and average WGI across 15 emerging economies (2 of 2). Name positions are approximate where labels are shifted to avoid overlap.
:::

```{=latex}
\clearpage
\captionsetup[subfigure]{labelformat=parens,textformat=simple}
```

## Exchange-rate Baseline

### Monthly and next-quarter estimates

To test whether institutional quality changes the GPR--REER association, the baseline model adds each WGI and its interaction with GPR. Following the descriptive comparison, the [REER results](../1.%20Source%20of%20Truth/final/result_reer.md) report one country-fixed-effects regression for each WGI dimension, using the model in the Methodology subsection. Controls cover changes in the policy rate, inflation, log oil price, log global economic policy uncertainty, financial development and public debt/GDP, as well as log VIX. The monthly table reports these control estimates; the source contains the full quarterly estimates. The quarterly outcome is the **next** quarter's change in log REER, unlike the previous-quarter outcome shown in the branch 14 presentation.

In the regression tables, the columns are voice and accountability (VA), political stability (PS), government effectiveness (GE), regulatory quality (RQ), rule of law (RL), and control of corruption (CC). Each column is a separate regression. Monthly coefficients and standard errors are rounded to approximately two significant digits; the other tables generally use three.

Monthly estimates generally provide limited evidence that institutional quality changes the GPR--REER association. Table 5 presents the monthly baseline regressions for changes in log REER. Each column uses a different governance indicator, with geopolitical risk, the indicator and their interaction included together. It also reports the control coefficients, clustered standard errors, observations and country count. The table provides the first comparison of whether the contemporaneous association between risk and the exchange rate varies with institutional quality. The GPR coefficient is conditional on a governance score of zero, while the interaction describes how that association changes with the score. Most interactions are not significant at 10%; the voice-and-accountability interaction is an exception.

```{=latex}
\Needspace{6.5in}
\begingroup
\setlength{\tabcolsep}{3pt}
```
: Monthly REER regression {#tbl-reer}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $-0.00011$ | $-0.00035$ | $-0.000088$ | $-0.00016$ | $-0.00019$ | $-0.00020$ |
|  | $(0.00021)$ | $(0.00028)$ | $(0.00029)$ | $(0.00041)$ | $(0.00026)$ | $(0.00023)$ |
| WGI | $0.0020$ | $0.00019$ | $0.0033^{**}$ | $0.0041^{*}$ | $0.0014$ | $0.00042$ |
|  | $(0.0025)$ | $(0.0016)$ | $(0.0014)$ | $(0.0021)$ | $(0.0031)$ | $(0.0021)$ |
| WGI×GPR | $-0.00064^{*}$ | $-0.00036$ | $-0.00023$ | $-0.000046$ | $-0.00032$ | $-0.00036$ |
|  | $(0.00031)$ | $(0.00039)$ | $(0.00052)$ | $(0.00060)$ | $(0.00037)$ | $(0.00044)$ |
| `\makebox[0pt][l]{\textbf{Results on Controls of the Model}}`{=latex}`<strong class="control-heading">Results on Controls of the Model</strong>`{=html} | | | | | | |
| Policy rate | $0.0014^{***}$ | $0.0014^{***}$ | $0.0014^{***}$ | $0.0014^{***}$ | $0.0014^{***}$ | $0.0014^{***}$ |
|  | $(0.00042)$ | $(0.00042)$ | $(0.00042)$ | $(0.00041)$ | $(0.00041)$ | $(0.00042)$ |
| Inflation | $0.0018$ | $0.0018$ | $0.0018$ | $0.0018$ | $0.0018$ | $0.0018$ |
|  | $(0.0013)$ | $(0.0013)$ | $(0.0012)$ | $(0.0013)$ | $(0.0013)$ | $(0.0013)$ |
| Log oil price | $0.018^{**}$ | $0.018^{**}$ | $0.018^{**}$ | $0.018^{**}$ | $0.018^{**}$ | $0.018^{**}$ |
|  | $(0.0074)$ | $(0.0074)$ | $(0.0072)$ | $(0.0072)$ | $(0.0074)$ | $(0.0074)$ |
| Log VIX | $0.0029$ | $0.0029$ | $0.0032$ | $0.0029$ | $0.0029$ | $0.0029$ |
|  | $(0.0018)$ | $(0.0018)$ | $(0.0018)$ | $(0.0017)$ | $(0.0018)$ | $(0.0018)$ |
| Log global EPU | $0.0030$ | $0.0029$ | $0.0029$ | $0.0030$ | $0.0029$ | $0.0029$ |
|  | $(0.0019)$ | $(0.0019)$ | $(0.0019)$ | $(0.0019)$ | $(0.0019)$ | $(0.0019)$ |
| Financial dev. | $0.039$ | $0.041$ | $0.043$ | $0.039$ | $0.040$ | $0.041$ |
|  | $(0.026)$ | $(0.027)$ | $(0.026)$ | $(0.026)$ | $(0.026)$ | $(0.027)$ |
| Debt/GDP | $-0.00077^{***}$ | $-0.00078^{***}$ | $-0.00081^{***}$ | $-0.00077^{***}$ | $-0.00077^{***}$ | $-0.00078^{***}$ |
|  | $(0.00013)$ | $(0.00014)$ | $(0.00014)$ | $(0.00014)$ | $(0.00013)$ | $(0.00014)$ |
| Observations | 3,315 | 3,315 | 3,315 | 3,315 | 3,315 | 3,315 |
| Countries | 14 | 14 | 14 | 14 | 14 | 14 |

```{=latex}
\endgroup
```

Notes: 3,315 country-months, 14 emerging economies, February 2002--January 2022. WGI and all controls are lagged one month. Controls are changes in the named variables, except log VIX, which is in levels; financial dev. denotes financial development. Country-clustered standard errors are in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. Estimates match the available [result CSV](../output/model1_monthly_emerging_results.csv), subject to rounding.

The next-quarter model tests a later exchange-rate response but finds no significant GPR main or interaction coefficients at 10%. Table 6 reports the corresponding exchange-rate regressions. Instead of the monthly outcome, the dependent variable is the change in log REER in the following quarter. The six columns again separate governance dimensions and report the GPR, WGI and interaction estimates with clustered standard errors. This specification asks whether the relationship with geopolitical risk appears at a later horizon than in the monthly model. This result is consistent with imprecise estimates and should not be interpreted as proof that delayed responses are absent.

```{=latex}
\Needspace{2.3in}
```
: Next-quarter REER regression {#tbl-reer-quarterly}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $-0.00219$ | $-0.00211$ | $-0.00198$ | $-0.00220$ | $-0.00229$ | $-0.00232$ |
|  | $(0.00223)$ | $(0.00186)$ | $(0.00309)$ | $(0.00281)$ | $(0.00211)$ | $(0.00214)$ |
| WGI | $0.00426$ | $0.000502$ | $-0.000133$ | $0.00667$ | $0.00379$ | $0.00134$ |
|  | $(0.00631)$ | $(0.00547)$ | $(0.00647)$ | $(0.00589)$ | $(0.00830)$ | $(0.00508)$ |
| WGI×GPR | $-0.000436$ | $0.000767$ | $-0.00102$ | $-0.000228$ | $-0.00159$ | $-0.000800$ |
|  | $(0.00269)$ | $(0.00300)$ | $(0.00421)$ | $(0.00310)$ | $(0.00336)$ | $(0.00276)$ |

Notes: 1,104 country-quarters, 14 emerging economies, GPR quarters 2002-Q2--2022-Q1. Country-clustered standard errors are in parentheses. The cited quarterly result CSV was not found; estimates are transcribed from the results document.

The monthly GPR main coefficients are not significant at 10%. However, contrary to the introduction's broad statement about interactions, the voice-and-accountability interaction is negative and significant at 10%; government effectiveness and regulatory quality also have positive WGI main coefficients significant at 5% and 10%, respectively. A delayed response is one possible explanation for weak contemporaneous GPR estimates, not a finding established by these regressions. None of the next-quarter GPR or interaction coefficients is significant at 10%.

### Annual REER estimates

At annual frequency, GPR is significantly associated with REER changes at a WGI score of zero, but the interactions are not significant at 10%. Table 7 presents annual exchange-rate regressions for the six governance dimensions. The outcome is the annual change in mean log REER, and the explanatory variables include average standardized GPR, governance, their interaction and controls. This specification extends the baseline comparison to a longer frequency, where relationships may differ from monthly or next-quarter estimates. The GPR coefficient is negative in every column at a WGI score of zero. The table therefore provides limited evidence about moderation and cannot establish either a causal effect or the absence of buffering.

: Annual REER regressions {#tbl-reer-annual}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $-0.0144^{**}$ | $-0.0154^{**}$ | $-0.0152^{**}$ | $-0.0156^{**}$ | $-0.0148^{**}$ | $-0.0161^{***}$ |
|  | $(0.00611)$ | $(0.00629)$ | $(0.00519)$ | $(0.00545)$ | $(0.00514)$ | $(0.00473)$ |
| WGI | $0.0288$ | $0.00508$ | $0.0206$ | $0.0407^{*}$ | $0.0292$ | $0.0314^{*}$ |
|  | $(0.0189)$ | $(0.0139)$ | $(0.0134)$ | $(0.0194)$ | $(0.0225)$ | $(0.0173)$ |
| WGI×GPR | $0.00461$ | $0.000715$ | $-0.00237$ | $-0.00219$ | $0.00358$ | $0.00651$ |
|  | $(0.00570)$ | $(0.00639)$ | $(0.00744)$ | $(0.00565)$ | $(0.00778)$ | $(0.00627)$ |

Notes: 273 country-years, 14 emerging economies, 2002--2021. Clustered standard errors in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. The cited annual result CSV was not found; estimates are taken from the supplied REER results document.

GPR is negative and significant in all six annual specifications at a WGI score of zero; none of the interactions is significant at 10%. These associations do not establish causal responses or prove that buffering is absent.

The absence of significant annual interactions motivates the two proposed channel tests described in the introduction. One possible hypothesis is that another model variable is associated with the interaction and influences its estimated coefficient. The supplied correlation document does not report a correlation between debt/GDP and the GPR--WGI interaction, so that claim cannot be assessed from these files. The following regressions examine the proposed outcomes but do not establish an indirect effect on REER.

## Channel 1: Debt/GDP and Capital Flows

### Debt/GDP

The first channel test examines whether GPR and institutional quality are associated with changes in public debt relative to GDP. The annual control-outcome model in the REER results uses the change in the debt-to-GDP ratio as the dependent variable:

$$
\Delta DebtGDP_{i,t}=\alpha_i+\beta_1\overline{GPR}^{z}_{i,t}
+\beta_2 WGI_{i,t}
+\beta_3(WGI_{i,t}\times\overline{GPR}^{z}_{i,t})
+\gamma'X^{(-debt)}_{i,t}+\varepsilon_{i,t}.
$$ {#eq-debt}

Here $\Delta DebtGDP$ is the annual difference in the debt-to-GDP ratio, and $X^{(-debt)}$ contains the other annual controls from the REER model. The regression includes country fixed effects and country-clustered standard errors. It covers the same 273 country-years and 14 countries as the annual REER model. Its principal estimates are shown below.

Five debt/GDP interactions are negative and significant at the 10% level. Table 8 changes the outcome from REER to the annual change in public debt relative to GDP. It reports separate estimates for each governance dimension, retaining geopolitical risk, WGI and their interaction, together with the other model controls. The purpose is to examine whether the public-sector debt burden is associated with risk and institutions before considering capital flows. The control-of-corruption interaction is not significant at 10%. These results concern changes in the debt ratio, not a direct measure of capital flows, and do not demonstrate transmission to exchange rates.

```{=latex}
\Needspace{2.3in}
```
: Annual debt/GDP change regression {#tbl-debt-interaction}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $-0.624$ | $-1.50^{*}$ | $0.261$ | $0.303$ | $-0.834$ | $-0.589$ |
|  | $(0.607)$ | $(0.710)$ | $(0.678)$ | $(0.713)$ | $(0.626)$ | $(0.593)$ |
| WGI | $-2.91^{*}$ | $0.0359$ | $1.88$ | $-1.06$ | $-3.14$ | $-0.802$ |
|  | $(1.59)$ | $(1.48)$ | $(1.25)$ | $(2.17)$ | $(2.20)$ | $(1.99)$ |
| WGI×GPR | $-2.06^{***}$ | $-1.76^{**}$ | $-2.82^{**}$ | $-2.43^{*}$ | $-2.34^{*}$ | $-1.81$ |
|  | $(0.521)$ | $(0.656)$ | $(1.01)$ | $(1.15)$ | $(1.31)$ | $(1.10)$ |

Notes: Country-clustered standard errors in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. These estimates use the annual **change** in debt/GDP, not the annual **percentage change** reported for a different sample in the branch 14 presentation. The cited control-outcome CSV was not found; estimates are taken from the supplied results document. These associations do not establish debt/GDP as a causal transmission channel.

Five interaction coefficients are negative and significant at 10%, whereas the GPR main coefficient is significant only in the political-stability specification. That coefficient is negative at a political-stability score of zero, indicating a lower change in debt/GDP at that score rather than the increase suggested in the introduction. It may seem counterintuitive if higher geopolitical risk is expected to increase public debt burdens. Its interpretation is conditional: the GPR association at another WGI score also depends on the interaction coefficient. One possible explanation is that emerging economies' public financing structures and borrowing constraints shape governments' responses to risk. Changes in GDP can also affect the debt ratio independently of borrowing. These explanations are hypotheses, not mechanisms established by the regression.

The debt/GDP result reflects public financing conditions rather than directly measuring private investors' risk and return assessments. Debt/GDP captures a public-sector dimension of financial exposure: it compares outstanding government debt with the size of the economy. Changes in this ratio can reflect government borrowing and repayment as well as changes in GDP, so it is not itself a measure of public capital flows. Geopolitical risk and institutional quality may be associated with fiscal pressures and borrowing conditions, potentially affecting this public debt burden.

Capital flows provide a complementary perspective on cross-border investment. In particular, private investors may adjust their holdings of domestic assets as geopolitical risk changes their assessment of potential losses or expected returns. Stronger institutions could influence those assessments by shaping confidence in policy, property rights and contract enforcement. Such investment decisions may affect demand for domestic currency and, consequently, exchange rates. Nevertheless, capital flows can also involve public actors, and the flow regressions do not directly measure investors' risk assessments or returns; the proposed transmission mechanism is not established by these associations alone.

### Capital Flows

**Significant result overview.** The annual capital-flow specifications have no statistically significant GPR--WGI interactions, although some GPR and WGI main coefficients are significant. The separately reported capital-inflow specification has one interaction significant at the 10% level, an exception to the introduction's general statement about annual capital-flow interactions. The corresponding script and result CSVs are available, but the regressions have not been independently rerun for this paper.

**Theoretical explanation.** Geopolitical risk may affect cross-border capital flows, while institutional quality could alter investors' responses. A regression of flows on GPR and WGI does not alone establish that flows transmit an effect to REER.

**Empirical model.** For both annual flow outcomes, the working model is:

$$
\bar{y}_{i,t}=\alpha_i+\beta_1\overline{GPR}^{z}_{i,t}
+\beta_2 WGI_{i,t}
+\beta_3(WGI_{i,t}\times\overline{GPR}^{z}_{i,t})
+\gamma'X_{i,t}+\varepsilon_{i,t}.
$$ {#eq-flow}

Here $\bar{y}_{i,t}$ is the annual mean flow, $\overline{GPR}^{z}_{i,t}$ is the annual mean of monthly standardized GPR, $WGI_{i,t}$ is one current-year governance score, and $\alpha_i$ is a country fixed effect. Country-clustered standard errors are used. Controls include changes in the annual means of the policy rate, inflation, log oil prices, log global economic policy uncertainty, financial development and debt/GDP, plus the annual mean of log VIX. The capital-flow outcome is the annual mean of quarterly flows in million US dollars.

The annual capital-flow model finds no significant GPR--WGI interactions at the 10% level. Table 9 reports the model using a separate cross-border flow series. Each column shows the estimated relationship with geopolitical risk, one governance indicator and their interaction, with country fixed effects and controls included in the underlying regression. The outcome is the annual average of quarterly flows in million US dollars. The table addresses whether the risk--flow association varies with institutions, a possible part of the proposed financial channel. Several conditional main coefficients are significant. The nine-country sample is smaller than the REER sample and warrants caution when comparing results.

: Annual capital-flow estimates reported in the working results {#tbl-capital-flow}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $1610$ | $2080^{***}$ | $909$ | $2100$ | $1860^{*}$ | $1690^{*}$ |
|  | $(907)$ | $(419)$ | $(976)$ | $(1420)$ | $(936)$ | $(758)$ |
| WGI | $-3350$ | $-1790$ | $-9690^{***}$ | $-3930$ | $-1980$ | $-4830$ |
|  | $(2460)$ | $(1840)$ | $(2800)$ | $(2860)$ | $(2610)$ | $(3270)$ |
| WGI×GPR | $944$ | $375$ | $1010$ | $-824$ | $303$ | $-143$ |
|  | $(1960)$ | $(886)$ | $(1630)$ | $(1820)$ | $(788)$ | $(936)$ |

Notes: 173 country-years, nine emerging economies, 2002--2021; one regression per WGI dimension. Country-clustered standard errors are in parentheses. $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. Source: [working results](../1.%20Source%20of%20Truth/result_working.md) and [result CSV](../output/model1_annual_emerging_capital_flow_results.csv).

**Result analysis.** In the working results, political-stability GPR is positive and significant at 1%, and the rule-of-law and control-of-corruption GPR coefficients are positive at 10%. Government effectiveness has a negative WGI coefficient significant at 1%. These main effects are conditional on the other interacted variable being zero. All six interaction estimates are statistically insignificant at 10%; this does not prove that buffering is absent.

The [capital-inflow results](../1.%20Source%20of%20Truth/final/result_portfolioinflow.md) instead use the annual mean of monthly gross capital inflows, in billion US dollars. The sample comprises 212 country-years across 14 emerging economies, 2002--2021. An observation requires all twelve monthly flows. Coverage differs by country, including partial security coverage for some economies; the outcome is not directly comparable in scale or sample to the capital-flow table.

A separate capital-inflow model finds one significant interaction, qualifying the broader statement that annual flow interactions are insignificant. Table 10 examines annual capital inflows rather than the separate capital-flow measure. The dependent variable is the annual mean of monthly foreign-investor capital inflows, expressed in billion US dollars. As in the preceding model, each column includes one governance measure, geopolitical risk, their interaction, controls and country fixed effects. This analysis offers a more specific view of investment in domestic securities as a potential channel. The voice-and-accountability interaction is negative and significant at 10%, whereas the other interactions are not. Differences in units, coverage and sample size mean that these coefficients should not be compared directly with those in Table 9.

```{=latex}
\Needspace{3in}
```
: Annual capital-inflow estimates {#tbl-portfolio-inflow}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $0.619$ | $0.397$ | $0.133$ | $0.695$ | $0.462$ | $0.432$ |
|  | $(0.523)$ | $(0.854)$ | $(0.455)$ | $(1.02)$ | $(0.692)$ | $(0.720)$ |
| WGI | $0.935$ | $1.23$ | $1.92$ | $1.73$ | $2.60^{*}$ | $2.54^{*}$ |
|  | $(0.875)$ | $(0.856)$ | $(1.12)$ | $(1.03)$ | $(1.41)$ | $(1.39)$ |
| WGI×GPR | $-2.43^{*}$ | $-0.152$ | $0.691$ | $-0.916$ | $-1.17$ | $0.0632$ |
|  | $(1.27)$ | $(0.376)$ | $(1.11)$ | $(0.981)$ | $(1.01)$ | $(0.431)$ |

Notes: Country-clustered standard errors in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. Country fixed effects and the annual controls described above are included. The reported estimates match the [result CSV](../output/model1_annual_emerging_portfolio_inflow_results.csv), subject to rounding.

The voice-and-accountability interaction is negative and significant at 10%; the other five interactions and all six GPR main coefficients are not significant at 10%. The rule-of-law and control-of-corruption WGI main coefficients are positive and significant at 10%, conditional on GPR being zero.

The working file also reports correlations between each country's annual GPR--capital-flow correlation and its average WGI score, ranging from $0.058$ to $0.524$ across the six dimensions for nine countries. The accompanying [scatter plots](../output/correlation_annual_gpr_capital_flow_and_wgi_emerging.html) plot those country-level correlations against average WGI; they do **not** plot capital flow against the GPR--WGI interaction. These descriptive correlations are not regression interaction estimates.

For capital inflows, the comparable cross-country correlations are negative across all six WGI dimensions, ranging from $-0.633$ for voice and accountability to $-0.321$ for political stability. Each country name represents its GPR--inflow correlation and its 2000 and 2002--2023 average WGI; countries contribute different numbers of annual observations. These cross-country associations are not estimates of the regression interaction.

Table 11 presents a descriptive comparison between average governance and each country's annual GPR--capital-inflow correlation. Each entry is a cross-country correlation for one WGI dimension, rather than a coefficient from the capital-inflow regression. The comparison helps visualize whether the historical association between geopolitical risk and inflows differs across countries with different governance scores. All six reported correlations are negative, with varying magnitudes. These statistics complement the model results but are not used as regressors in the flow model. They do not control for other country characteristics or establish that governance changes the causal effect of risk on flows.

```{=latex}
\Needspace{2.3in}
```
: Annual GPR--capital-inflow correlations and average WGI {#tbl-inflow-correlation}

| WGI dimension | Cross-country correlation |
|:--|--:|
| Voice and accountability | $-0.633$ |
| Political stability | $-0.321$ |
| Government effectiveness | $-0.401$ |
| Regulatory quality | $-0.546$ |
| Rule of law | $-0.478$ |
| Control of corruption | $-0.416$ |

```{=latex}
\clearpage
\captionsetup[subfigure]{labelformat=empty,textformat=empty,skip=0pt}
```

::: {#fig-inflow-wgi layout-ncol=1}
![Voice and accountability](paper_figures/inflow_va.png){#fig-inflow-va width=72%}

![Political stability](paper_figures/inflow_pv.png){#fig-inflow-pv width=72%}

![Government effectiveness](paper_figures/inflow_ge.png){#fig-inflow-ge width=72%}

Annual GPR--capital-inflow correlation and average WGI across 14 emerging economies (1 of 2). Name positions are approximate where labels are shifted to avoid overlap.
:::

```{=latex}
\clearpage
\addtocounter{figure}{-1}
```

::: {#fig-inflow-wgi-continued layout-ncol=1}
![Regulatory quality](paper_figures/inflow_rq.png){#fig-inflow-rq width=72%}

![Rule of law](paper_figures/inflow_rl.png){#fig-inflow-rl width=72%}

![Control of corruption](paper_figures/inflow_cc.png){#fig-inflow-cc width=72%}

Annual GPR--capital-inflow correlation and average WGI across 14 emerging economies (2 of 2). Name positions are approximate where labels are shifted to avoid overlap.
:::

```{=latex}
\clearpage
\captionsetup[subfigure]{labelformat=parens,textformat=simple}
```

The requested scatter plot of capital flow against the GPR--WGI interaction was not found in the supplied results; the plots above and in the working file show different quantities.

**Connection to the main topic.** The evidence does not establish a capital-flow transmission mechanism to REER. The small number of country clusters and differences in flow coverage require particular caution.

## Channel 2: Capital-flow Volatility

**Significant result overview.** The capital-flow volatility channel shows no significant GPR--WGI interactions across the three reported frequencies. The latest branch 14 presentation reports monthly, quarterly and annual volatility regressions for 14 emerging economies. Government effectiveness has a positive main coefficient significant at 10% monthly and at 5% quarterly and annually; annual GPR is negative and significant at 5% in that specification. The negative GPR result cited in the introduction is therefore specific to the annual government-effectiveness model, conditional on a WGI score of zero. These are presentation-reported estimates whose underlying result files have not been located.

**Theoretical explanation.** Institutional quality could affect how capital flows respond to geopolitical shocks. Volatility of capital inflows is distinct from the level of capital flows analyzed in Channel 1.

**Empirical model.** The presentation defines monthly volatility as the three-month rolling standard deviation of capital inflows, in billion US dollars. Quarterly and annual outcomes are means of the monthly volatility measures within the period. Its specification is:

$$
CFV_{i,t}=\alpha_i+\beta_1 GPR^z_{i,t}+\beta_2 WGI_{i,s}
+\beta_3(WGI_{i,s}\times GPR^z_{i,t})
+\gamma'X_{i,t-1}+\varepsilon_{i,t}.
$$ {#eq-volatility}

Here $CFV$ is the relevant volatility measure, $\alpha_i$ is a country fixed effect, and $X$ denotes the controls. Monthly and quarterly WGI use $s=t-1$; annual WGI uses $s=t$. The tables report country-clustered inference.

Monthly capital-flow volatility does not show a significant institutional interaction, although government effectiveness has a significant positive main coefficient. Table 12 reports the presentation's monthly capital-inflow volatility regressions. Volatility is measured as the rolling three-month standard deviation of monthly inflows, rather than the level of inflows. Each column considers a separate governance dimension and includes geopolitical risk, governance, their interaction and controls. The table asks whether the association between risk and short-term flow volatility differs with institutional quality. The government-effectiveness coefficient is significant at 10% when GPR is zero. Parentheses contain clustered p-values, not standard errors, and the underlying result files have not been located.

```{=latex}
\Needspace{3in}
```
: Monthly volatility regression reported in the presentation {#tbl-volatility}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $0.0686$ | $0.0713$ | $0.00450$ | $0.0819$ | $0.0522$ | $0.0521$ |
|  | $(0.485)$ | $(0.338)$ | $(0.964)$ | $(0.581)$ | $(0.546)$ | $(0.529)$ |
| WGI | $-0.653$ | $-0.273$ | $1.24^{*}$ | $-0.197$ | $0.00970$ | $0.215$ |
|  | $(0.176)$ | $(0.618)$ | $(0.057)$ | $(0.740)$ | $(0.978)$ | $(0.812)$ |
| WGI×GPR | $-0.269$ | $0.0653$ | $0.116$ | $-0.0750$ | $-0.127$ | $0.0186$ |
|  | $(0.276)$ | $(0.325)$ | $(0.400)$ | $(0.648)$ | $(0.409)$ | $(0.831)$ |

Notes: 2,567 country-months, 14 emerging economies, February 2002--January 2022. Clustered $p$-values are in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$.

The quarterly volatility results also show no significant GPR--WGI interactions at 10%. Table 13 reports the presentation's quarterly volatility regressions, using the quarterly average of the monthly rolling volatility measure. The same six governance dimensions are examined separately with geopolitical risk, their interaction and controls. Moving to a quarterly frequency helps assess whether the association observed at monthly frequency persists after aggregation. The government-effectiveness coefficient is positive and significant at 5% when GPR is zero. The numbers in parentheses are clustered p-values. As with the monthly presentation estimates, missing underlying result files prevent independent reproduction of this table at present.

```{=latex}
\Needspace{2.3in}
```
: Quarterly volatility regression reported in the presentation {#tbl-volatility-quarterly}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $0.161$ | $0.189$ | $0.0236$ | $0.281$ | $0.159$ | $0.170$ |
|  | $(0.309)$ | $(0.338)$ | $(0.888)$ | $(0.398)$ | $(0.377)$ | $(0.393)$ |
| WGI | $-0.571$ | $-0.213$ | $1.27^{**}$ | $-0.136$ | $0.213$ | $0.334$ |
|  | $(0.275)$ | $(0.707)$ | $(0.039)$ | $(0.817)$ | $(0.641)$ | $(0.723)$ |
| WGI×GPR | $-0.780$ | $0.0918$ | $0.373$ | $-0.349$ | $-0.402$ | $0.0740$ |
|  | $(0.121)$ | $(0.544)$ | $(0.277)$ | $(0.454)$ | $(0.411)$ | $(0.755)$ |

Notes: 859 country-quarters, 14 emerging economies, 2002-Q2--2022-Q1. Clustered $p$-values are in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$.

Annual volatility is associated separately with government effectiveness and GPR in the government-effectiveness specification, but not through a significant interaction. Table 14 reports annual regressions using the annual average of monthly capital-inflow volatility. This final frequency provides a longer-horizon comparison with the monthly and quarterly volatility specifications. Each column includes a governance dimension, geopolitical risk, their interaction and controls, with country fixed effects. In the government-effectiveness specification, the WGI coefficient is positive and the GPR coefficient is negative, both significant at 5% and conditional on the other interacted variable being zero. No interaction is significant at 10%. The parenthesized values are clustered p-values, and the presentation's underlying results have not been independently reproduced from the missing files.

```{=latex}
\Needspace{3in}
```
: Annual volatility regression reported in the presentation {#tbl-volatility-annual}

| Variable | VA | PS | GE | RQ | RL | CC |
|:------|----:|----:|----:|----:|----:|----:|
| GPR | $-0.230$ | $-0.0765$ | $-0.334^{**}$ | $-0.207$ | $-0.238$ | $-0.133$ |
|  | $(0.153)$ | $(0.612)$ | $(0.021)$ | $(0.437)$ | $(0.176)$ | $(0.420)$ |
| WGI | $-0.962$ | $-0.470$ | $1.31^{**}$ | $-0.337$ | $-0.426$ | $0.109$ |
|  | $(0.161)$ | $(0.379)$ | $(0.017)$ | $(0.586)$ | $(0.435)$ | $(0.891)$ |
| WGI×GPR | $-0.639$ | $0.234$ | $0.573$ | $0.121$ | $-0.248$ | $0.313$ |
|  | $(0.110)$ | $(0.323)$ | $(0.154)$ | $(0.792)$ | $(0.563)$ | $(0.412)$ |

Notes: 204 country-years, 14 emerging economies, 2002--2021. Clustered $p$-values are in parentheses; $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$.

**Result analysis.** The presentation reports government-effectiveness coefficients of $1.2381$ ($p=0.057$), $1.2736$ ($p=0.039$), and $1.3133$ ($p=0.017$), respectively, for monthly, quarterly and annual volatility. Its annual GPR coefficient in that specification is $-0.3343$ ($p=0.021$). Both main coefficients are conditional on the other interacted variable being zero. The presentation's claim of no significant monthly or quarterly effects overlooks the significant government-effectiveness main coefficients.

Two other monthly specifications in the repository cover different samples of 10 and 24 countries and report different interaction signs. They should not be combined with the presentation's 14-country estimates without reconciling their data and methods.

**Connection to the main topic.** The reported results do not establish that volatility mediates the relationship between GPR and REER. The scripts and result CSVs underlying the branch 14 volatility tables were not found and should be supplied before treating those estimates as reproduced.

# Conclusion

In this paper, we investigate whether stronger institutional quality provides protection to emerging market exchange rates under geopolitical shocks. After taking the mean of WGIs, REER shows a stronger correlation with lagged annual GPR. Based on this annual convention, we show that geopolitical risk has a significant effect on exchange rate movements in emerging markets. However, we do not identify any significant interactions between WGIs and GPR.

We then pivot our study to the "public-debt channel" and the "capital flow volatility channel." As for the public-debt channel, the debt-to-GDP ratio model shows that five interactions are significantly negative. In contrast, the results from the capital flow volatility channel are unanimously insignificant, indicating that we cannot conclude that there is an observable cushioning effect from institutional quality.

# References {.unnumbered}

```{=latex}
\begingroup
\setlength{\parindent}{0pt}
\raggedright
```

::: {.apa-reference}
Abdel-Latif, H., & El-Gamal, M. (2020). Financial liquidity, geopolitics, and oil prices. *Energy Economics, 87*, 104482. https://doi.org/10.1016/j.eneco.2019.104482
:::

::: {.apa-reference}
Apergis, N., Bonato, M., Gupta, R., & Kyei, C. (2018). Does geopolitical risks predict stock returns and volatility of leading defense companies? Evidence from a nonparametric approach. *Defence and Peace Economics, 29*(6), 684--696. https://doi.org/10.1080/10242694.2017.1292097
:::

::: {.apa-reference}
Baker, S., Bloom, N., & Davis, S. (2016). Measuring economic policy uncertainty. *The Quarterly Journal of Economics, 131*(4), 1593--1636.
:::

::: {.apa-reference}
Balcilar, M., Bonato, M., Demirer, R., & Gupta, R. (2018). Geopolitical risks and stock market dynamics of the BRICS. *Economic Systems, 42*(2), 295--306.
:::

::: {.apa-reference}
Banerjee, A. K., Şensoy, A., & Goodell, J. W. (2024). Volatility connectedness between geopolitical risk and financial markets: Insights from pandemic and military crisis periods. *International Review of Economics & Finance, 96*, 103740. https://doi.org/10.1016/j.iref.2024.103740
:::

::: {.apa-reference}
Banerjee, D., Ghosal, A., & Mukherjee, I. (2019). Prediction of gold price movement using geopolitical risk as a factor. In A. Abraham, P. Dutta, J. Mandal, A. Bhattacharya, & S. Dutta (Eds.), *Emerging technologies in data mining and information security* (pp. 879--886). Springer. https://doi.org/10.1007/978-981-13-1501-5_77
:::

::: {.apa-reference}
Baur, D., & Smales, L. (2020). Hedging geopolitical risk with precious metals. *Journal of Banking & Finance, 117*, 105823. https://doi.org/10.1016/j.jbankfin.2020.105823
:::

::: {.apa-reference}
Behera, C., Priyadarsini, B., & Patnaik, D. (2024). Impact of geopolitical risk and crude oil prices on stock return. *Bulletin of Monetary Economics and Banking, 27*(1), 45--58.
:::

::: {.apa-reference}
Beirne, J., & Renzhi, N. (2024). Debt shocks and the dynamics of output and inflation in emerging economies. *Journal of International Money and Finance, 148*, 103167. https://doi.org/10.1016/j.jimonfin.2024.103167
:::

::: {.apa-reference}
Beirne, J., & Renzhi, N. (2025). *Geopolitical risk, capital flow volatility, and asset market spillovers* (ADB Economics Working Paper Series No. 820). Asian Development Bank. https://doi.org/10.22617/WPS250470-2
:::

::: {.apa-reference}
Broto, C., Díaz-Cassou, J., & Erce, A. (2011). Measuring and explaining the volatility of capital flows to emerging countries. *Journal of Banking & Finance, 35*(8), 1941--1953.
:::

::: {.apa-reference}
Caballero, J., & Gadanecz, B. (2023). *Did interest rate guidance in emerging markets work?* (BIS Working Paper No. 1080). Bank for International Settlements. https://www.bis.org/publications/working-paper-1080-did-interest-rate-guidance-emerging-markets-work
:::

::: {.apa-reference}
Caldara, D., & Iacoviello, M. (2022). Measuring geopolitical risk. *American Economic Review, 112*(4), 1194--1225. https://doi.org/10.1257/aer.20191823
:::

::: {.apa-reference}
Choi, I. (2001). Unit root tests for panel data. *Journal of International Money and Finance, 20*(2), 249--272.
:::

::: {.apa-reference}
Christiano, L., Eichenbaum, M., & Evans, C. (1999). Monetary policy shocks: What have we learned and to what end? In J. B. Taylor & M. Woodford (Eds.), *Handbook of macroeconomics* (Vol. 1, pp. 65--148). Elsevier.
:::

::: {.apa-reference}
Das, D., Kannadhasan, M., & Bhattacharyya, M. (2019). Do the emerging stock markets react to international economic policy uncertainty, geopolitical risk and financial stress alike? *North American Journal of Economics and Finance, 48*, 1--19.
:::

::: {.apa-reference}
De Crescenzio, A., & Lepers, E. (2025). Extreme capital flow episodes from the global financial crisis to COVID-19: An exploration with monthly data. *Open Economies Review, 36*(1), 105--136. https://doi.org/10.1007/s11079-023-09745-2
:::

::: {.apa-reference}
Demiralay, S., & Kilincarslan, E. (2019). The impact of geopolitical risks on travel and leisure stocks. *Tourism Management, 75*, 460--476.
:::

::: {.apa-reference}
Gadanecz, B., Miyajima, K., & Urban, J. (2014). How might EME central banks respond to the influence of global monetary factors? In Bank for International Settlements (Ed.), *The transmission of unconventional monetary policy to the emerging markets* (Vol. 78, pp. 45--69). Bank for International Settlements. https://www.bis.org/publ/bppdf/bispap78c_rh.pdf
:::

::: {.apa-reference}
Gkillas, K., Gupta, R., & Pierdzioch, C. (2020). Forecasting realized gold volatility: Is there a role of geopolitical risks? *Finance Research Letters, 35*, 101280. https://doi.org/10.1016/j.frl.2019.08.028
:::

::: {.apa-reference}
Hachicha, F. (2024). Sentiment investor, exchange rates, geopolitical risk and developing stock market: Evidence of co-movements in the time-frequency domain during Russia Ukraine war. *Review of Behavioral Finance, 16*(3), 486--509. https://doi.org/10.1108/RBF-04-2023-0119
:::

::: {.apa-reference}
Hoque, M., & Zaidi, M. (2020). Global and country-specific geopolitical risk uncertainty and stock return of fragile emerging economies. *Borsa Istanbul Review, 20*(3), 197--213.
:::

::: {.apa-reference}
Izzeldin, M., Muradoğlu, Y. G., Pappas, V., Petropoulou, A., & Sivaprasad, S. (2023). The impact of the Russian-Ukrainian war on global financial markets. *International Review of Financial Analysis, 87*, 102598. https://doi.org/10.1016/j.irfa.2023.102598
:::

::: {.apa-reference}
Jiang, Y., Tian, G., Wu, Y., & Mo, B. (2022). Impacts of geopolitical risks and economic policy uncertainty on Chinese tourism-listed company stock. *International Journal of Finance & Economics, 27*(1), 320--333. https://doi.org/10.1002/ijfe.2155
:::

::: {.apa-reference}
Kalemli-Özcan, Ş., & Unsal, F. (2023). Global transmission of Fed hikes: The role of policy credibility and balance sheets. *Brookings Papers on Economic Activity*, 169--225. https://www.brookings.edu/articles/global-transmission-of-fed-hikes/
:::

::: {.apa-reference}
Liu, J., Ma, F., Tang, Y., & Zhang, Y. (2019). Geopolitical risk and oil volatility: A new insight. *Energy Economics, 84*, 104548. https://doi.org/10.1016/j.eneco.2019.104548
:::

::: {.apa-reference}
Ma, S. (2026). Geopolitical risk and exchange rate returns in Asia. *Emerging Markets Finance and Trade, 62*(4), 1209--1222. https://doi.org/10.1080/1540496X.2025.2553793
:::

::: {.apa-reference}
Magud, N., & Pienknagura, S. (2023). *External shocks, policies, and tail-shifts in real exchange rates* (IMF Working Paper No. 2023/129). International Monetary Fund.
:::

::: {.apa-reference}
Mansour-Ichrakieh, L., & Zeaiter, H. (2019). The role of geopolitical risks on the Turkish economy opportunity or threat. *North American Journal of Economics and Finance, 50*, 101000. https://doi.org/10.1016/j.najef.2019.101000
:::

::: {.apa-reference}
Mei, D., Ma, F., Liao, Y., & Wang, L. (2020). Geopolitical risk uncertainty and oil future volatility: Evidence from MIDAS models. *Energy Economics, 86*, 104624. https://doi.org/10.1016/j.eneco.2019.104624
:::

::: {.apa-reference}
Qin, Y., Hong, K., Chen, J., & Zhang, Z. (2020). Asymmetric effects of geopolitical risks on energy returns and volatility under different market conditions. *Energy Economics, 90*, 104851. https://doi.org/10.1016/j.eneco.2020.104851
:::

::: {.apa-reference}
Renzhi, N., & Beirne, J. (2025). Global shocks and monetary policy transmission in emerging markets. *Emerging Markets Finance and Trade, 61*(3), 786--803. https://doi.org/10.1080/1540496X.2024.2443621
:::

::: {.apa-reference}
Romelli, D. (2022). The political economy of reforms in central bank design: Evidence from a new dataset. *Economic Policy, 37*(112), 641--688.
:::

::: {.apa-reference}
Saiz, A., & Simonsohn, U. (2013). Proxying for unobservable variables with internet document-frequency. *Journal of the European Economic Association, 11*(1), 137--165.
:::

::: {.apa-reference}
Salisu, A., Ogbonna, A., Lasisi, L., & Olaniran, A. (2022). Geopolitical risk and stock market volatility in emerging markets: A GARCH--MIDAS approach. *The North American Journal of Economics and Finance, 62*, 101755.
:::

::: {.apa-reference}
Sharpe, W. (1964). Capital asset prices: A theory of market equilibrium under conditions of risk. *Journal of Finance, 19*(3), 425--442.
:::

::: {.apa-reference}
Smales, L. (2021). Geopolitical risk and volatility spillovers in oil and stock markets. *The Quarterly Review of Economics and Finance, 80*, 358--366.
:::

::: {.apa-reference}
Wang, K.-H., Su, C.-W., & Umar, M. (2021). Geopolitical risk and crude oil security: A Chinese perspective. *Energy, 219*, 119555. https://doi.org/10.1016/j.energy.2020.119555
:::

::: {.apa-reference}
World Bank. (n.d.). *Worldwide Governance Indicators* [Data set]. Retrieved November 29, 2026, from https://www.worldbank.org/en/publication/worldwide-governance-indicators
:::

::: {.apa-reference}
Yilmazkuday, H. (2024). Geopolitical risk and stock prices. *European Journal of Political Economy, 83*, 102553.
:::

::: {.apa-reference}
Zhang, D., & Chen, R. (2025). The impact of economic uncertainty on cross-border capital flows. *Emerging Markets Finance and Trade, 61*(11), 3423--3445.
:::

::: {.apa-reference}
Zhang, Y., He, J., He, M., & Li, S. (2023). Geopolitical risk and stock market volatility: A global perspective. *Finance Research Letters, 53*, 103620. https://doi.org/10.1016/j.frl.2022.103620
:::

```{=latex}
\endgroup
```

# Appendices {.unnumbered}

[Include supplementary material if needed.]
