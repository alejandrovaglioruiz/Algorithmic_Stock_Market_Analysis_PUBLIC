# Algorithmic Stock Market Analysis – Trading Behaviour Predictor

## Overview

An independently developed Python algorithm designed to analyse historical stock price behaviour, identify recurring market patterns and calculate the historical probability of subsequent positive price movements.

Originally developed using Tesla (TSLA) stock data, the algorithm uses a pattern-based approach that can be adapted to other equities.

The project explores how recurring sequences of price movements can be categorised and analysed to identify potentially informative market behaviour.

## Methodology

The algorithm processes historical price data through two main stages:

### 1. Data Processing and Movement Classification

Historical candle opening prices are provided to the program and processed to calculate sequential price differences.

Each movement is classified into one of six directional categories according to its magnitude:

| Classification | Price movement |
|---|---|
| +1 | 0 to +0.9 |
| +2 | +0.9 to +1.3 |
| +3 | +1.3 and above |
| -1 | -0.9 to 0 |
| -2 | -1.3 to -0.9 |
| -3 | Below -1.3 |

These classifications convert numerical price movements into discrete states, allowing the algorithm to identify recurring sequences rather than analysing each price movement independently.

### 2. Pattern Recognition and Probability Analysis

The algorithm examines consecutive sequences of three classified movements.

For each unique sequence, it records whether the subsequent movement was positive or non-positive.

By aggregating these observations, it calculates the historical percentage of occurrences in which each sequence was followed by a positive movement.

The resulting database provides a statistical overview of recurring market patterns and their associated historical outcomes.

## Timeframe Variations

The project includes different timeframe implementations:

- **5MF:** Designed for analysing five-minute market data.
- **1MF:** Designed for analysing one-minute market data.

These variations allow the same general analytical approach to be applied at different temporal resolutions.

## Technologies

- Python
- Historical price data processing
- Algorithmic pattern recognition
- Statistical frequency analysis
- Numerical categorisation

## Project Structure

- `T_B_5_5mf.py` – Five-minute market behaviour analysis implementation, originally developed for Tesla stock.
- `T_B_5_1mf.py` – Corresponding one-minute implementation.

## Objective

The objective of this project was to investigate whether historical sequences of stock price movements exhibit recurring patterns and whether these patterns contain useful information about subsequent market behaviour.

The algorithm provides a framework for analysing historical market behaviour through discrete movement classification and conditional probability calculations.

## Disclaimer

This project is an independent experimental market analysis tool. Historical pattern frequencies do not guarantee future outcomes, and the algorithm does not establish trading profitability or provide financial advice.

For privacy reasons not all files have been uploaded to the repository
