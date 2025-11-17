# Token Bucket Rate Limiter (Practice Project)

This project implements a **Token Bucket rate limiter** in Python and tests it using both **local simulations** and **real HTTP requests** from [this](https://official-joke-api.appspot.com/random_joke) test joke api.

## Features

- Customizable **capacity** and **fill rate**
- Four traffic simulation phases:
  - **Burst traffic** (high-intensity short spike)
  - **Pause** (no traffic)
  - **Steady traffic** (consistent request rate)
  - **Overload traffic** (extreme request rate)
- Real HTTP testing using a public API endpoint
- Console logs showing:
  - Current token count
  - Allowed requests (`200 OK`)
  - Blocked requests (`429 Too Many Requests`)

## How It Works

Each request checks whether at least one token is available:
if tokens >= 1:
consume token → request allowed
else:
request rejected

Tokens refill over time based on the configured fill rate.

## Running the Tests

For function testing run:

```python
python test.py
```

For tesing with real HTTP request run:

```python
python api_test.py
```
