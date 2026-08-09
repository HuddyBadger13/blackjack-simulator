# Blackjack Math Simulator

A Python-based blackjack simulator built to explore the mathematics behind blackjack through programming.

The project begins as a basic playable blackjack game and will gradually incorporate probability, expected value, simulations, and more advanced mathematical analysis.

## Version 1 — Blackjack Simulator

Version 1 establishes the foundation of the project by implementing the core rules and mechanics of blackjack.

### Current Features

* Standard 52-card deck
* Random deck shuffling
* Player and dealer hands
* Hit and stand functionality
* Correct card values for numbered cards and face cards
* Aces dynamically valued as 1 or 11
* Dealer automatically hits below 17 and stands on 17 or higher
* Player and dealer bust detection
* Natural blackjack detection
* Win, loss, and push determination
* Dealer hole card remains hidden until the round ends

## Project Roadmap

### Version 1 — Blackjack Simulator

Build a functional blackjack game and establish the underlying game logic.

### Version 2 — Probability Analysis

Use the cards remaining in the deck to calculate probabilities associated with different blackjack hands and decisions.

### Version 3 — Expected Value

Analyze player decisions using expected value and compare the mathematical value of actions such as hitting and standing.

### Version 4 — Simulation

Run large numbers of simulated blackjack hands and compare experimental results with theoretical probabilities.

### Future Versions

Explore more advanced topics such as optimal strategy, variance, statistical analysis, multiple-deck games, and other mathematical concepts related to blackjack.

## Why I Built This

The purpose of this project is not just to create a blackjack game. The larger goal is to use blackjack as a way to connect mathematics with computer programming.

As the project develops, blackjack provides a practical environment for exploring concepts including:

* Probability
* Conditional probability
* Expected value
* Combinatorics
* Statistics
* Monte Carlo simulation
* Optimization

Each version of the project will build on the previous one, allowing the mathematical analysis to become progressively more advanced.

## Technologies

* Python
* Python `random` module

## Running Version 1

Clone the repository and run:

```bash
python blackjack.py
```

Then follow the terminal prompts to hit or stand.