# Max Profit Property Builder 🏗️

A Streamlit web application that computes the optimal mix of properties (Theatres, Pubs, Commercial Parks) to maximize total earnings given a fixed number of time units.

## 🚀 Live Demo

(Add your Render URL here once deployed)
Example:

https://max-profit-property-builder.onrender.com

## 📌 Problem Overview

Mr. X owns unlimited land and can build properties one at a time.
Each property:

Takes a fixed build time

Generates earnings per time unit after completion

The goal is to determine the best combination of properties that maximizes total earnings within n time units.

## 🏢 Property Details
Property	Build Time	Earnings / Unit Time
Theatre (T)	5 units	$1500
Pub (P)	4 units	$1000
Commercial Park (C)	10 units	$2000

Constraints

Only one property can be built at a time

Earnings start only after construction completes

Unlimited land available

## 🧠 Solution Approach

Uses Dynamic Programming

Evaluates all feasible build sequences

Maximizes total earnings based on remaining operational time

Efficient for all reasonable input sizes

## 🖥️ Application Features

Interactive input for time units

Displays:

Maximum earnings

Optimal number of each property

Clean and responsive UI built with Streamlit

## 🛠️ Tech Stack

Python 3

Streamlit

Dynamic Programming

## 📂 Project Structure
.
├── app.py
├── requirements.txt
└── README.md

## ⚙️ Local Setup
1️⃣ Clone Repository
git clone https://github.com/naveenk-DS/Max-Profit-Property-Builder.git
cd Max-Profit-Property-Builder

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run Application
streamlit run app.py

## ☁️ Deployment (Render)

Environment: Python 3

Build Command:

pip install -r requirements.txt


Start Command:

streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
