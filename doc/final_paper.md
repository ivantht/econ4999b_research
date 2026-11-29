---
title: "Can Institutions Buffer for Emerging Market Exchange Rates Movement under Geopolitical Shocks?"
author: "Chun Wai Tsui, Hiu Tong Tsoi, Wing Sum Chan"
date: "November 2026"
date-format: "MMMM YYYY"
abstract: |
  [Summarize the research question, methods, preliminary findings, and limitations.]
format:
  html:
    css: final_paper.css
    number-sections: true
    toc: false
    format-links: false
  pdf:
    documentclass: article
    fontsize: 10pt
    papersize: letter
    geometry: margin=1.2in
    number-sections: true
    tbl-cap-location: top
    fig-cap-location: bottom
---

# Introduction

## Situation

Geopolitical risk encompasses threats or events involving armed conflict, terrorism, and tensions between states. This paper examines whether institutional quality changes the association between geopolitical risk and the real effective exchange rate (REER), and whether capital flows or capital-flow volatility may be relevant transmission channels.

[Introduce the setting and explain why exchange rates and institutions matter for emerging markets.]

## Complication

The presentation motivates the question with the experiences of Kazakhstan and Georgia following the Russia-Ukraine war. This comparison is illustrative and does not by itself establish the effect of institutional quality.

[Explain the uncertainty or research gap that makes the question important.]

## Question

[State the central research question and identify the proposed capital-flow and capital-flow-volatility channels.]

## Answer

[Summarize the models, the verified findings for each channel, the contribution, and the paper's structure.]

# Literature Review and Hypotheses

## Related Literature

The presentation identifies the country-specific geopolitical risk index of Caldara and Iacoviello (2022) as the measure of geopolitical risk and the Worldwide Governance Indicators (WGI) as a proxy for institutional quality.

[Review the relevant literature on geopolitical risk, institutions, exchange rates, capital flows, and capital-flow volatility. Verify and add citations.]

## Hypotheses

[Develop testable hypotheses for institutional buffering and each proposed channel, explaining their theoretical basis and expected signs.]

# Statistics

## Stylized Facts

Beirne and Renzhi (2025) find that higher geopolitical risk is associated with greater portfolio-flow volatility, higher bond yields, and lower stock prices. Their full-sample baseline exchange-rate effect is not statistically significant, although dynamic estimates indicate depreciation after geopolitical shocks. The authors use country fixed-effects panel regressions on monthly data for 29 economies from 2000 to 2023, complemented by a panel structural VAR. Their baseline controls include domestic policy rates, industrial production and inflation; global oil prices, financial volatility and economic policy uncertainty; and financial development, central-bank independence and public debt relative to GDP.

For our analysis, we obtain data on institutional quality across 29 countries using indicators defined by the World Bank. Higher indicator values imply stronger institutions. The Worldwide Governance Indicators describe six aspects of institutional quality, summarized in Table 1.

```{=latex}
\begingroup
\renewcommand{\arraystretch}{1.35}
\begin{longtable}{@{}p{0.35\linewidth}p{0.60\linewidth}@{}}
\caption{WGI aspects and descriptions}\label{tbl-wgi-aspects}\\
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
Voice and Accountability & Democratic participation and media freedom \\
\midrule
Political Stability & Absence of politically motivated violence \\
\midrule
Government Effectiveness & Public service and infrastructure quality \\
\midrule
Regulatory Quality & Market-friendly policies and economic freedom \\
\midrule
Rule of Law & Property rights and contract enforcement \\
\midrule
Control of Corruption & Public transparency and anti-bribery enforcement \\
\end{longtable}
\endgroup
```

::: {.content-visible when-format="html"}
: WGI aspects and descriptions {#tbl-wgi-aspects}

| WGI Aspect | Description |
|:-----------|:------------|
| Voice and Accountability | Democratic participation and media freedom |
| Political Stability | Absence of politically motivated violence |
| Government Effectiveness | Public service and infrastructure quality |
| Regulatory Quality | Market-friendly policies and economic freedom |
| Rule of Law | Property rights and contract enforcement |
| Control of Corruption | Public transparency and anti-bribery enforcement |
:::

[Present descriptive statistics, patterns, tables, and figures for the key variables and samples. Identify their sources and periods.]

## Variable Interpretation and Relevance

[Explain what each key variable measures, including whether an increase in REER represents appreciation under the data source's convention. Briefly connect the observed patterns to the findings without implying causality.]

: Description of variables {#tbl-variables}

| Variable          | Description                                                        |
|:------------------|:-------------------------------------------------------------------|
| $GPR_{i,t}^{z}$   | Country-standardized geopolitical risk.                            |
| $WGI_{i,t-1}$     | Lagged governance indicator.                                       |
| $y_{i,t}^{j}$     | Log REER or capital-flow volatility, depending on the specification. |

# Data and Methodology

## Data

The analysis uses the real effective exchange rate, country-specific geopolitical risk, WGI measures, capital flows, and portfolio-flow volatility. Samples differ across specifications and are identified alongside the results below.

[Document data sources, definitions, transformations, sample periods, country coverage, and missing observations for each specification.]

## Methodology

The presentation's emerging-economy subsample specification relates the outcome to standardized geopolitical risk, lagged institutional quality, their interaction, lagged controls, and country fixed effects:

$$
\begin{aligned}
y_{i,t}^{j}
  ={}& \beta_1 GPR_{i,t}^{z} + \beta_2 WGI_{i,t-1} \\
     &+ \beta_3(WGI_{i,t-1} \times GPR_{i,t}^{z})
     + \gamma'X_{i,t-1} + \delta_i + \varepsilon_{i,t}.
\end{aligned}
$$ {#eq-subsample}

Here, $y_{i,t}^{j}$ is either capital-flow volatility or the log REER, $GPR_{i,t}^{z}$ is standardized within country over the months used in the regression, $WGI_{i,t-1}$ is the lagged, uncentered governance score, $X_{i,t-1}$ denotes lagged controls, and $\delta_i$ denotes country fixed effects. The interaction coefficient describes how the GPR association changes with a one-point increase in WGI; the GPR coefficient is the association at a WGI score of zero.

The analysis also considers capital-flow levels and capital-flow volatility as potential channels. Figure 1 summarizes the proposed relationships; the reported regressions do not by themselves establish that either channel transmits an effect to the exchange rate.

```{=latex}
\begin{figure}[htbp]
  \centering
  \fbox{\parbox[c][0.55in][c]{0.25\textwidth}{\centering
    Geopolitical risk\\and institutional quality}}
  \quad$\longrightarrow$\quad
  \fbox{\parbox[c][0.55in][c]{0.23\textwidth}{\centering
    Capital flows}}
  \quad$\longrightarrow$\quad
  \fbox{\parbox[c][0.55in][c]{0.23\textwidth}{\centering
    Real effective\\exchange rate}}

  \vspace{0.2in}
  \fbox{\parbox[c][0.55in][c]{0.32\textwidth}{\centering
    Geopolitical risk\\and institutional quality}}
  \quad$\longrightarrow$\quad
  \fbox{\parbox[c][0.55in][c]{0.32\textwidth}{\centering
    Capital-flow volatility}}
  \caption{Proposed relationships and transmission channels}
  \label{fig:channels}
\end{figure}
```

```{=html}
<figure class="channels-figure">
  <div class="channel-row">
    <div class="channel-box"><span>Geopolitical risk<br>and institutional quality</span></div>
    <span class="channel-arrow" aria-hidden="true">&rarr;</span>
    <div class="channel-box">Capital flows</div>
    <span class="channel-arrow" aria-hidden="true">&rarr;</span>
    <div class="channel-box"><span>Real effective<br>exchange rate</span></div>
  </div>
  <div class="channel-row">
    <div class="channel-box"><span>Geopolitical risk<br>and institutional quality</span></div>
    <span class="channel-arrow" aria-hidden="true">&rarr;</span>
    <div class="channel-box">Capital-flow volatility</div>
  </div>
  <figcaption>Figure 1: Proposed relationships and transmission channels</figcaption>
</figure>
```

[Specify each model, its controls, estimation method, standard errors, and identification limitations. Verify the proposed channel interpretation.]

# Findings

## Exchange-rate Baseline

The presentation's quarterly and annual REER estimates match the coefficients and significance levels reported in [Model 1](../1.%20Source%20of%20Truth/model1.md), subject to rounding. In the annual sample of 273 country-years across 14 emerging economies, the GPR coefficient is negative and statistically significant in all six governance specifications, while none of the interaction coefficients is significant at the 10% level. The GPR coefficient is the association at a WGI score of zero; it is not the marginal effect at every level of governance.

The quarterly table uses the **previous-quarter** REER change as its outcome. Government effectiveness and regulatory quality have positive WGI coefficients significant at 5%, while the GPR and interaction terms are not significant at 10%. Its timing differs from a contemporaneous quarterly specification and should not be interpreted as a forward response. The presentation's monthly table reports 3,315 observations across 14 economies, whereas the monthly results documented in Model 1 cover 6,583 observations across 28 countries; the presentation's monthly estimates therefore remain unverified against that file. Moreover, its claim of no significant monthly results conflicts with its own reported significant terms.

The presentation's debt/GDP regression table is marked as unfinished. Model 1 separately reports a debt-only regression of annual REER change on the annual change in debt/GDP: the coefficient is $-0.005052$ (clustered standard error $0.001297$), based on the same 273 country-years. This association is not a completed regression of debt/GDP on GPR and institutions, nor evidence of a causal channel.

## Channel 1: Capital Flows

**Significant result overview.** The working results report no statistically significant GPR--WGI interactions in the annual capital-flow specifications, although some GPR and WGI main coefficients are significant. The separately reported portfolio-inflow specification has one interaction significant at the 10% level. The referenced regression scripts and result CSVs are absent from this repository, so these estimates are provisional and have not been independently reproduced.

**Theoretical explanation.** Geopolitical risk may affect cross-border capital flows, while institutional quality could alter investors' responses. A regression of flows on GPR and WGI does not alone establish that flows transmit an effect to REER.

**Empirical model.** The annual working model uses country fixed effects, country-clustered standard errors, standardized GPR, one WGI dimension and their interaction. Controls include the policy rate, inflation, oil prices, VIX, global economic policy uncertainty, financial development and debt/GDP. The capital-flow outcome is the annual mean of quarterly flows in million US dollars.

: Annual capital-flow estimates reported in the working results {#tbl-capital-flow}

| WGI dimension | WGI | GPR | WGI $\times$ GPR |
|:--|--:|--:|--:|
| Voice and accountability | $-3347.33$ (2458.71) | $1607.63$ (906.76) | $944.14$ (1957.53) |
| Political stability | $-1785.97$ (1844.87) | $2084.38^{***}$ (418.76) | $374.55$ (885.78) |
| Government effectiveness | $-9688.26^{***}$ (2795.93) | $908.88$ (975.65) | $1009.59$ (1634.82) |
| Regulatory quality | $-3928.13$ (2862.65) | $2103.55$ (1424.37) | $-824.01$ (1823.58) |
| Rule of law | $-1984.39$ (2612.48) | $1861.82^{*}$ (936.16) | $303.07$ (788.20) |
| Control of corruption | $-4832.59$ (3274.34) | $1693.75^{*}$ (757.68) | $-143.19$ (936.11) |

Notes: 173 country-years, nine emerging economies, 2002--2021; one regression per WGI dimension. Country-clustered standard errors are in parentheses. $^{*}p<0.10$, $^{**}p<0.05$, $^{***}p<0.01$. Source: [working results](../1.%20Source%20of%20Truth/result_working.md); the underlying regression output and script are unavailable here.

**Result analysis.** In the working results, political-stability GPR is positive and significant at 1%, and the rule-of-law and control-of-corruption GPR coefficients are positive at 10%. Government effectiveness has a negative WGI coefficient significant at 1%. These main effects are conditional on the other interacted variable being zero. All six interaction estimates are statistically insignificant at 10%; this does not prove that buffering is absent.

Using annual mean monthly portfolio inflow instead, the working file reports 212 country-years across 14 economies. Its voice-and-accountability interaction is $-2.427$ (standard error $1.269$), significant at 10%; the other five interactions are not significant at 10%. This outcome is in billion US dollars and is not directly comparable in scale or sample to the capital-flow table.

The working file also reports correlations between each country's annual GPR--capital-flow correlation and its average WGI score, ranging from $0.058$ to $0.524$ across the six dimensions for nine countries. The accompanying [scatter plots](../output/correlation_annual_gpr_capital_flow_and_wgi_emerging.html) plot those country-level correlations against average WGI; they do **not** plot capital flow against the GPR--WGI interaction. These descriptive correlations are not regression interaction estimates.

**Connection to the main topic.** The preliminary evidence does not establish a capital-flow transmission mechanism to REER. The missing regression artifacts and small number of country clusters require particular caution.

## Channel 2: Capital-flow Volatility

**Significant result overview.** Two available monthly volatility specifications give different interaction estimates and cover different samples. In the 10-country specification, government effectiveness and rule of law have positive interactions significant at 5% and 10%, respectively. In the separate 24-country specification, the corresponding interactions are negative and significant at 10% and 5%, respectively. These differences prevent a common buffering conclusion without reconciling the specifications.

**Theoretical explanation.** Institutional quality could affect how portfolio flows respond to geopolitical shocks. Volatility of portfolio inflows is distinct from the level of capital flows analyzed in Channel 1.

**Empirical model.** Both available results use monthly measures of portfolio-inflow volatility based on a three-month standard deviation and report country-clustered inference. They use different input panels and samples; the 10-country specification covers 2,081 observations and the separate replication-cleaned specification covers 4,609 observations across 24 countries. The 24-country specification uses country fixed effects. The table below reports each result on its own terms.

: Monthly volatility interaction estimates from two specifications {#tbl-volatility}

| Sample | WGI dimension | GPR | WGI $\times$ GPR |
|:--|:--|--:|--:|
| 10 countries | Regulatory quality | $-0.0341$ ($p=0.250$) | $0.1004$ ($p=0.153$) |
| 10 countries | Government effectiveness | $-0.0247$ ($p=0.267$) | $0.1120$ ($p=0.046$) |
| 10 countries | Rule of law | $-0.0269$ ($p=0.449$) | $0.0529$ ($p=0.098$) |
| 24 countries | Regulatory quality | $-0.641$ (0.514) | $-0.774$ (0.475) |
| 24 countries | Government effectiveness | $-0.620$ (0.491) | $-0.630$ (0.324) |
| 24 countries | Rule of law | $-0.585$ (0.460) | $-0.340$ (0.154) |

Notes: The first three rows report coefficients and clustered $p$-values from the [10-country results](../output/capital_flow_volatility_wgi_results.csv); the remaining rows report coefficients and clustered standard errors from the [24-country results](../output/replication_cleaned_volatility_wgi_results.csv). In the latter, interaction $p$-values are 0.038 for rule of law and 0.064 for government effectiveness; regulatory quality is not significant at 10%. The GPR coefficients are not significant at 10% in either set.

**Result analysis.** No matching quarterly or annual regressions of a capital-flow-volatility outcome were located. Annual regressions of capital-flow or portfolio-inflow levels are not substitutes for volatility regressions. The supplied presentation discusses this channel but does not contain a matching volatility results table.

**Connection to the main topic.** Neither monthly specification establishes that volatility mediates the relationship between GPR and REER. Further work should reconcile the samples and model definitions and estimate the requested quarterly and annual volatility models before drawing a channel conclusion.

## Subsample Checks

The presentation ranks ten emerging economies by their 2000--2021 average score for each WGI dimension and compares the top and bottom three. It then removes China, reranks the remaining nine, and re-estimates the groups. The presentation reports that the exchange-rate interactions vary across governance dimensions and that most volatility interactions in the ten-country comparison are not statistically significant.

[Verify estimates, sample sizes, standard errors, significance levels, and robustness checks against the underlying results before reporting them. The presentation contains inconsistent significance labels for the real-export rule-of-law estimate.]

# Conclusion

[Restate the research problem and question, the hypotheses and proposed channels, the data and methods, and the verified findings for both channels. Conclude with implications, limitations, and directions for future research, including sample differences and uncertainty around the proposed channels.]

# References {.unnumbered}

1. Caldara, D., & Iacoviello, M. (2022). [Complete and verify reference details.]
2. Beirne, J., & Renzhi, N. (2025). *Geopolitical Risk, Capital Flow Volatility, and Asset Market Spillovers*. ADB Economics Working Paper No. 820. https://doi.org/10.22617/WPS250470-2
3. [Add the WGI source and other cited literature using a consistent reference style.]

# Appendices {.unnumbered}

[Include supplementary material if needed.]
